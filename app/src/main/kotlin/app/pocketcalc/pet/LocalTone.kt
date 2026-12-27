package app.pocketcalc.pet

import org.json.JSONArray
import org.json.JSONObject
import java.io.InputStream
import java.text.Normalizer
import java.util.zip.GZIPInputStream
import kotlin.math.exp
import kotlin.math.ln
import kotlin.math.sqrt

/** A short-lived input. Never put turns into PetMemory, telemetry or a model prompt. */
internal class ToneTurn(val mine: Boolean, val at: Long, val text: String)

/** Only existing rule signals can trigger a spoken conflict or reconciliation event. */
internal data class Tone(val mood: String?, val eventMood: String?)

/** CPU inference for the character TF-IDF / logistic regression export. Only the weights are cached. */
internal class LocalTone private constructor(json: JSONObject) {
    private val labels = listOf("cheerful", "loving", "low", "neutral", "tense")
    private val vocabulary = json.getJSONArray("features").let { a ->
        (0 until a.length()).associateBy { a.getString(it) }
    }
    private fun JSONArray.weights(n: Int): DoubleArray {
        require(length() == n)
        return DoubleArray(n) { getDouble(it).also { v -> require(v.isFinite()) } }
    }
    private val idf = json.getJSONArray("idf").weights(vocabulary.size)
    private val bias = json.getJSONArray("intercept").weights(labels.size)
    private val coefficients = Array(labels.size) {
        json.getJSONArray("coefficients").getJSONArray(it).weights(vocabulary.size)
    }
    init {
        require(vocabulary.isNotEmpty() && idf.all { it > 0 })
        val names = json.getJSONArray("classes")
        require(names.length() == labels.size && labels.indices.all { names.getString(it) == labels[it] })
    }

    internal fun predict(window: String): Pair<String, Double> {
        val text = whitespace.replace(window.lowercase(), " ")
        // Python's character n-grams count Unicode code points, including emoji.
        val points = text.codePoints().toArray()
        val counts = mutableMapOf<Int, Int>()
        for (n in 2..5) for (start in 0..points.size - n) {
            val id = vocabulary[String(points, start, n)] ?: continue
            counts[id] = (counts[id] ?: 0) + 1
        }
        val totals = DoubleArray(labels.size)
        var squared = 0.0
        for ((id, count) in counts) {
            val value = (1.0 + ln(count.toDouble())) * idf[id]
            squared += value * value
            for (i in totals.indices) totals[i] += value * coefficients[i][id]
        }
        val norm = if (squared == 0.0) 1.0 else sqrt(squared)
        for (i in totals.indices) totals[i] = bias[i] + totals[i] / norm
        val best = totals.indices.maxBy { totals[it] }
        return labels[best] to 1.0 / totals.sumOf { exp(it - totals[best]) }
    }

    companion object {
        // The Android asset merger expands files ending in .gz and strips the extension.
        const val ASSET = "pet/emotion-v2.bin"
        private val whitespace = Regex("[\\s\\p{Z}\\u0085]{2,}")
        private var cached: LocalTone? = null

        internal fun read(input: InputStream): LocalTone = input.use {
            GZIPInputStream(it).bufferedReader().use { reader -> LocalTone(JSONObject(reader.readText())) }
        }

        @Synchronized
        fun load(asset: () -> InputStream): LocalTone = cached ?: read(asset()).also { cached = it }

        /** Defer to the existing analyzer. A model guess alone may change expression, never announce a fight. */
        fun analyze(turns: List<ToneTurn>, now: Long, model: () -> LocalTone): Tone {
            val recent = turns.filter { it.at in (now - ChatMood.WINDOW_MS)..now && it.text.isNotBlank() }
            val rule = ChatMood.of(recent.map { Felt.of(it.mine, it.at, it.text) }, now)
            if (rule != null) return Tone(rule, rule)
            val last = recent.takeLast(4)
            val skip = Tone(null, null)
            if (last.size < 4 || last.all { it.mine == last.first().mine } || last.any { it.text.length > 512 }) return skip
            return try {
                val window = last.joinToString(" ") {
                    val speaker = if (it.mine == last.first().mine) "a" else "b"
                    speaker + ": " + Normalizer.normalize(it.text.trim(), Normalizer.Form.NFC)
                }
                val (label, score) = model().predict(window)
                val threshold = if (label == "tense") 0.70 else 0.60
                Tone(label.takeIf { it != "neutral" && score >= threshold }, null)
            } catch (_: Exception) {
                skip
            }
        }
    }
}
