package app.pocketcalc.pet

import java.io.File
import org.junit.Assert.assertEquals
import org.junit.Test

class LocalToneTest {
    private val now = 10_000_000L
    private val model by lazy { LocalTone.load { File("src/main/assets", LocalTone.ASSET).inputStream() } }
    private val indirect = listOf("You keep interrupting me", "You never listen either",
        "Stop talking over me", "I don't want to argue with you anymore")

    private fun turns(lines: List<String>, reversed: Boolean = false) =
        lines.mapIndexed { i, line -> ToneTurn((i % 2 == 0) != reversed, now - 5 + i, line) }

    @Test fun matchesExportIncludingEmojiAndTanglish() {
        fun check(input: String, label: String, probability: Double) {
            val (name, score) = model.predict(input)
            assertEquals(label, name)
            assertEquals(probability, score, 1e-8)
        }
        check("a: We won! 🎉 b: Yay! a: So happy right now b: We did it", "cheerful", 0.6821390818)
        check("a: miss u chellam b: love u too a: en thangam ❤️ b: seekiram va", "loving", 0.7969611745)
        check("a: I feel so lonely today b: Want a call? a: I'm still sad about moving b: I'm here", "low", 0.8523914485)
    }

    @Test fun indirectConflictChangesExpressionWithoutAnnouncingAFight() {
        for (reverse in listOf(false, true)) {
            val result = LocalTone.analyze(turns(indirect, reverse), now) { model }
            assertEquals(Tone("tense", null), result)
            assertEquals(ChatReaction.TENSE, ChatReaction.of(result.mood, false, 80, 14))
        }
    }

    @Test fun avoidsScoringMissingOneSidedOrExpiredContext() {
        val messages = turns(indirect)
        for (batch in listOf(emptyList(), messages.take(3), messages.map { ToneTurn(true, it.at, it.text) },
            messages.map { ToneTurn(it.mine, now - ChatMood.WINDOW_MS - 1, it.text) },
            messages.map { ToneTurn(it.mine, now + 1, it.text) })) {
            assertEquals(Tone(null, null), LocalTone.analyze(batch, now) { throw AssertionError("Should skip") })
        }
    }

    @Test fun invalidWeightsDoNotBreakRulesOrCreateEvents() {
        val love = turns(listOf("love you", "miss you", "hugs", "ok"))
        assertEquals(Tone("loving", "loving"), LocalTone.analyze(love, now) { throw AssertionError("Rule wins") })
        assertEquals(Tone(null, null), LocalTone.analyze(turns(indirect), now) { LocalTone.read("broken".byteInputStream()) })
    }
}
