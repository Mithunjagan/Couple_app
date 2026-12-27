package app.pocketcalc.ui.theme

import android.content.Context
import android.content.res.Configuration
import androidx.compose.runtime.Immutable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.compose.ui.graphics.Color

/** What the paper behind everything is, under the doodles. */
enum class Ground { PLAIN, CURTAIN, RULED, HALFTONE, KOLAM, GINGHAM, AIRMAIL, WAVES, SMUDGES }

/** What moves in the air behind a screen. Slow, faint, and on a few frames a second ([Weather]). */
enum class Air { STILL, STARS, RAIN, STEAM, FIREFLIES, BEAM, PETALS, LEAVES, BUBBLES, PLANE, TIDE, TRACE, POP }

/**
 * One theme: its colours, its own set of doodles, its paper, its weather and the pen it's drawn with. [LookBook] has
 * them all. The colours keep the names [Palette] gave them for the first look, whatever colour they are here: "rose"
 * is the main colour, "mint" the second, "butter" the highlighter.
 */
@Immutable
class Look(
    /** Kept in the settings, so it never changes and is never given to another look. */
    val id: Int,
    val name: String,
    val tagline: String,
    val light: Boolean,
    /** The dark look a light one hands over to after dark, and in disappearing mode. */
    val afterDark: Int = 0,
    val pen: Pen = Pen.INK,
    val ground: Ground = Ground.PLAIN,
    val air: Air = Air.STILL,

    val night: Color,
    val glass: Color,
    val high: Color,
    val hero: Color,
    val divider: Color,
    /** The ink: outlines and edges. */
    val line: Color,
    val text: Color,
    val dim: Color,
    val faint: Color,

    val rose: Color,
    /** Rose as text or a thin line on the background: deeper than the fill on the light looks. */
    val roseText: Color = rose,
    val mint: Color,
    val butter: Color,
    val violet: Color,
    val peach: Color,
    val sky: Color,
    val heart: Color,
    /** Mint as small text on the background. */
    val mintText: Color,
    val danger: Color,
    /** Text and icons on rose, mint, butter and cream: dark in every look. */
    val ink: Color,
    val tealInk: Color = ink,
    val cream: Color,

    /** The wallpaper's doodles: nearly all in [doodle], a few in [doodleTint]. */
    val doodle: Color,
    val doodleTint: Color? = null,
    /** The paper's own pattern ([ground]). */
    val groundInk: Color = doodle,
    val doodles: List<String>,

    /** Mochi's room: the wall by day, and the rug. */
    val wall: Color,
    val rug: Color,
) {
    /** Butter as a line or as text: on light paper the yellow itself is too pale to read,
     *  so it deepens to amber. */
    val butterLine: Color get() = if (light) Color(0xFF9C6200) else butter

    /** Hearts and confetti thrown across the screen. */
    val sparks: List<Color> = listOf(heart, butter, rose, mint, heart, rose)
}

/** [a] mixed with [b]: 0 is all [a], 1 all [b]. */
internal fun mix(a: Color, b: Color, t: Float) = Color(
    red = a.red + (b.red - a.red) * t,
    green = a.green + (b.green - a.green) * t,
    blue = a.blue + (b.blue - a.blue) * t,
    alpha = a.alpha + (b.alpha - a.alpha) * t,
)

/**
 * The look in use. Everything reads it through [Palette] (and [Pen] shapes through [hand]), and it's Compose state, so
 * picking another repaints the whole app at once.
 */
object Looks {
    // Beside the app's other small settings, under names any calculator might have.
    private const val PREFS = "settings"
    private const val THEME = "theme"
    private const val STYLE = "style"
    private const val AUTO = "auto_dark"
    // What a light phone starts on: Strawberry Milk, whose dark pair is the first look.
    private const val LIGHT_START = 8

    /**
     * The look you picked or, until you pick one, the phone's: the first look when the phone is dark, Strawberry Milk
     * when it's light. [now] may differ: a light one hands over to its dark pair after dark.
     */
    val picked: Look get() = chosen ?: if (phoneDark) LookBook.Plum else lightStart

    // Null until a look is tapped; from then on the phone's light or dark no longer changes it.
    private var chosen by mutableStateOf<Look?>(null)
    private val lightStart = LookBook.of(LIGHT_START)

    /** Whether the phone is set to dark: read at [load], then kept up to date by [AppTheme]. */
    internal var phoneDark by mutableStateOf(true)

    /** The pen you picked, or null for whichever each look comes with. */
    var pen by mutableStateOf<Pen?>(null)
        private set

    /** Light looks turn to their dark pair in the evening. */
    var dimsAfterDark by mutableStateOf(false)
        private set

    /** Set by [AppTheme], a minute at a time. */
    internal var evening by mutableStateOf(false)

    // How many screens want the lights off just now (disappearing mode).
    private var lightsOff by mutableIntStateOf(0)

    val now: Look
        get() {
            val mine = picked
            return if (mine.light && (lightsOff > 0 || dimsAfterDark && evening)) LookBook.of(mine.afterDark) else mine
        }

    val hand: Pen get() = pen ?: now.pen

    fun load(context: Context) {
        val prefs = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
        chosen = if (prefs.contains(THEME)) LookBook.of(prefs.getInt(THEME, 0)) else null
        phoneDark = isDark(context.resources.configuration)
        pen = Pen.entries.getOrNull(prefs.getInt(STYLE, -1))
        dimsAfterDark = prefs.getBoolean(AUTO, false)
    }

    /** A phone that doesn't say keeps the first look. */
    internal fun isDark(config: Configuration) = (config.uiMode and Configuration.UI_MODE_NIGHT_MASK) != Configuration.UI_MODE_NIGHT_NO

    fun pick(context: Context, look: Look) {
        chosen = look
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit().putInt(THEME, look.id).apply()
    }

    fun use(context: Context, pen: Pen?) {
        this.pen = pen
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit().putInt(STYLE, pen?.ordinal ?: -1).apply()
    }

    fun dimAfterDark(context: Context, on: Boolean) {
        dimsAfterDark = on
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit().putBoolean(AUTO, on).apply()
    }

    internal fun lightsOut() { lightsOff++ }
    internal fun lightsOn() { lightsOff-- }
}
