import app.pocketcalc.pet.*;
import org.json.*;
import java.nio.file.*;
import java.util.*;

/** Replay captured first attempts with their original state. No inference, retries or HTTP. */
class VoiceReplay {
    public static void main(String[] args) throws Exception {
        var root = Path.of("reports/mochi-v2.4-audit/data");
        var rows = new JSONArray(Files.readString(Path.of("reports/mochi-v2.3-audit/data/voice_new.json")));
        var summary = new JSONObject();
        var failures = new JSONArray();
        for (int i = 0; i < rows.length(); ++i) {
            var r = rows.getJSONObject(i);
            var attempts = r.getJSONArray("attempts");
            if (attempts.length() == 0) {
                summary.increment("missing");
                continue;
            }
            var raw = attempts.getJSONObject(0).optString("raw","");
            var input = new JSONObject(r.getString("input"));
            var check = new PetLines.Check(r.getString("event"), r.getInt("streak"), r.getString("time"),
                    r.getInt("hunger"), r.getInt("energy"), input.optString("memory",null),
                    List.of(), List.of(), List.of(r.optString("you"),r.optString("partner"),r.optString("couple")));
            var issue = PetLines.INSTANCE.rejection(raw, check);
            summary.increment(issue == null ? "accepted" : issue.name());
            if (issue != null) failures.put(new JSONObject().put("id",r.getString("id"))
                    .put("reason",issue.name()).put("raw",raw));
        }
        System.out.println(summary);
        var output = new JSONObject().put("n",rows.length()).put("counts",summary).put("rejected",failures)
            .put("scope","Recorded first attempts, text checks only. No history, disliked lines, animation checks, retries or fallback.");
        Files.writeString(root.resolve("voice-replay.json"),output.toString(2));
    }
}
