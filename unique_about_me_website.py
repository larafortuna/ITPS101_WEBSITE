from flask import Flask, request, render_template_string

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>My Little Corner</title>
<style>
    :root {
        --ink: #302b46;
        --purple: #7b61c9;
        --pink: #f2b9d5;
        --cream: #fffaf4;
        --lavender: #eee8ff;
    }
    * { box-sizing: border-box; }
    body {
        margin: 0;
        font-family: "Trebuchet MS", Arial, sans-serif;
        color: var(--ink);
        background:
            radial-gradient(circle at 8% 15%, #ffe0ef 0, transparent 24%),
            radial-gradient(circle at 90% 85%, #dcd4ff 0, transparent 28%),
            #f8f4ff;
        min-height: 100vh;
    }
    .topbar {
        max-width: 1100px;
        margin: auto;
        padding: 25px 24px;
        display: flex;
        align-items: center;
        justify-content: space-between;
    }
    .brand {
        font-weight: 900;
        letter-spacing: 1px;
        color: var(--purple);
        font-size: 19px;
    }
    .brand span { color: #d77da9; }
    .small-note {
        font-size: 12px;
        letter-spacing: 2px;
        text-transform: uppercase;
        color: #8e83a8;
    }
    .layout {
        max-width: 1100px;
        margin: 15px auto 50px;
        padding: 0 24px;
        display: grid;
        grid-template-columns: 0.9fr 1.4fr;
        gap: 24px;
        align-items: start;
    }
    .panel {
        background: rgba(255, 250, 244, 0.88);
        border: 1px solid rgba(255,255,255,0.9);
        border-radius: 26px;
        padding: 27px;
        box-shadow: 0 15px 45px rgba(83, 61, 128, 0.10);
        backdrop-filter: blur(8px);
    }
    .profile {
        position: relative;
        overflow: hidden;
        text-align: center;
    }
    .profile:before {
        content: "";
        position: absolute;
        width: 190px;
        height: 190px;
        border-radius: 50%;
        background: #eee5ff;
        top: -80px;
        right: -70px;
    }
    .sticker {
        position: relative;
        z-index: 1;
        display: inline-block;
        background: #fff;
        border: 2px dashed #d7c6f4;
        padding: 7px 13px;
        border-radius: 30px;
        font-size: 12px;
        transform: rotate(-4deg);
        color: #8b6fc1;
        margin-bottom: 20px;
    }
    .avatar {
        width: 115px;
        height: 115px;
        border-radius: 35px;
        margin: 0 auto 18px;
        display: grid;
        place-items: center;
        font-size: 55px;
        background: linear-gradient(145deg, #f7cce2, #d8ccff);
        border: 5px solid white;
        box-shadow: 0 8px 20px #cbbde5;
        transform: rotate(3deg);
    }
    h1 {
        font-size: clamp(28px, 4vw, 42px);
        margin: 0;
        letter-spacing: -1px;
    }
    .course {
        color: #8a7aab;
        font-weight: bold;
        margin: 9px 0 20px;
    }
    .intro {
        line-height: 1.7;
        font-size: 14px;
        color: #625a75;
    }
    .mini-title {
        margin: 25px 0 12px;
        font-size: 11px;
        letter-spacing: 2px;
        text-transform: uppercase;
        color: #a18bbd;
        font-weight: bold;
    }
    .tags {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
        justify-content: center;
    }
    .tag {
        background: #f0eaff;
        color: #7359b3;
        border-radius: 30px;
        padding: 8px 12px;
        font-size: 12px;
        font-weight: bold;
    }
    .right-column { display: grid; gap: 20px; }
    .section-head {
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 17px;
    }
    .section-head h2 {
        margin: 0;
        font-size: 21px;
    }
    .icon {
        width: 38px;
        height: 38px;
        display: grid;
        place-items: center;
        border-radius: 13px;
        background: var(--lavender);
        font-size: 20px;
    }
    .about-text { line-height: 1.8; color: #625a75; }
    .goal-card {
        background: linear-gradient(120deg, #f4eaff, #ffeaf4);
        border-radius: 20px;
        padding: 20px;
        line-height: 1.7;
        color: #655477;
        border: 1px solid white;
    }
    .goal-card strong { color: #7b61c9; }
    .edit-panel h2 { margin: 0 0 6px; font-size: 21px; }
    .edit-panel .hint { color: #9589a8; font-size: 13px; margin-bottom: 18px; }
    label {
        display: block;
        font-size: 12px;
        font-weight: bold;
        color: #75688e;
        margin: 13px 0 6px;
    }
    input, textarea {
        width: 100%;
        border: 1px solid #e4dced;
        border-radius: 12px;
        padding: 12px 13px;
        background: #fff;
        font: inherit;
        color: var(--ink);
        outline: none;
    }
    input:focus, textarea:focus {
        border-color: #a78be0;
        box-shadow: 0 0 0 3px #eee7ff;
    }
    textarea { min-height: 75px; resize: vertical; }
    button {
        width: 100%;
        margin-top: 18px;
        border: none;
        border-radius: 13px;
        padding: 14px;
        background: linear-gradient(100deg, #8066ca, #c17eb6);
        color: white;
        font-weight: bold;
        font-size: 15px;
        cursor: pointer;
        transition: transform .2s, box-shadow .2s;
    }
    button:hover {
        transform: translateY(-3px);
        box-shadow: 0 9px 18px #d5c4eb;
    }
    .footer {
        text-align: center;
        padding: 5px 20px 30px;
        color: #9b8eae;
        font-size: 12px;
        letter-spacing: 1px;
    }

    .guitar-box {
        background: linear-gradient(135deg, #fff5e8, #f2eaff);
        border: 1px solid #fff;
        border-radius: 22px;
        padding: 20px;
        margin-top: 18px;
    }
    .guitar-top {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 10px;
        flex-wrap: wrap;
        margin-bottom: 14px;
    }
    .guitar-top h3 { margin: 0; color: #7256a8; }
    .guitar-top small { color: #9585ad; }
    .guitar-neck {
        background: linear-gradient(90deg, #bd8b5c, #e4bd87, #c89664);
        border-radius: 14px;
        padding: 12px 10px;
        border: 3px solid #a8794b;
        box-shadow: inset 0 0 8px rgba(90, 50, 20, .18);
    }
    .string {
        display: block;
        width: 100%;
        height: 27px;
        margin: 4px 0;
        border: 0;
        border-radius: 7px;
        padding: 0;
        background:
            linear-gradient(to bottom, transparent 46%, #f8f1d9 47%, #fff 51%, #bcae92 56%, transparent 60%);
        cursor: pointer;
        transition: transform .1s, filter .1s;
    }
    .string:hover { filter: brightness(1.2); transform: scaleY(1.12); }
    .string:active { transform: scaleY(1.3); }
    .string-labels {
        display: grid;
        grid-template-columns: repeat(6, 1fr);
        text-align: center;
        color: #72513b;
        font-size: 11px;
        margin-top: 8px;
    }
    .guitar-controls {
        display: flex;
        gap: 8px;
        flex-wrap: wrap;
        margin-top: 14px;
    }
    .guitar-controls select {
        flex: 1;
        min-width: 130px;
        border: 1px solid #dfd3f0;
        border-radius: 10px;
        padding: 10px;
        background: white;
        color: #5d4c7d;
        font: inherit;
    }
    .guitar-controls button {
        width: auto;
        flex: 1;
        min-width: 120px;
        margin: 0;
        padding: 10px 14px;
        font-size: 13px;
    }
    .guitar-status {
        font-size: 12px;
        color: #8a79a5;
        margin: 12px 0 0;
        min-height: 18px;
    }

    @media (max-width: 780px) {
        .layout { grid-template-columns: 1fr; }
        .topbar { padding: 20px; }
        .small-note { display: none; }
    }
</style>
</head>
<body>
    <nav class="topbar">
        <div class="brand">MY LITTLE <span>CORNER ✦</span></div>
        <div class="small-note">A tiny website about me</div>
    </nav>

    <main class="layout">
        <section class="panel profile">
            <div class="sticker">✧ student scrapbook ✧</div>
            <div class="avatar">🌷</div>
            <h1>{{ profile.name or "Your Name" }}</h1>
            <p class="course">{{ profile.course or "Your course • Your school" }}</p>
            <p class="intro">{{ profile.about or "A little introduction about me goes here. Add your own story using the form!" }}</p>

            <div class="mini-title">Things I enjoy</div>
            <div class="tags">
                {% for hobby in hobbies %}
                    {% if hobby %}
                        <span class="tag">{{ hobby }}</span>
                    {% endif %}
                {% else %}
                    <span class="tag">Add your hobbies ✨</span>
                {% endfor %}
            </div>

            <div class="guitar-box">
                <div class="guitar-top">
                    <h3>🎸 My mini guitar</h3>
                    <small>Tap a string to play</small>
                </div>
                <div class="guitar-neck" aria-label="Interactive guitar strings">
                    <button class="string" type="button" data-note="E4" aria-label="Play high E string"></button>
                    <button class="string" type="button" data-note="B3" aria-label="Play B string"></button>
                    <button class="string" type="button" data-note="G3" aria-label="Play G string"></button>
                    <button class="string" type="button" data-note="D3" aria-label="Play D string"></button>
                    <button class="string" type="button" data-note="A2" aria-label="Play A string"></button>
                    <button class="string" type="button" data-note="E2" aria-label="Play low E string"></button>
                </div>
                <div class="string-labels">
                    <span>e</span><span>B</span><span>G</span><span>D</span><span>A</span><span>E</span>
                </div>
                <div class="guitar-controls">
                    <select id="chordSelect" aria-label="Choose guitar chord">
                        <option value="C">C major</option>
                        <option value="G">G major</option>
                        <option value="Am">A minor</option>
                        <option value="F">F major</option>
                        <option value="Em">E minor</option>
                    </select>
                    <button type="button" id="strumButton">Strum chord ♪</button>
                    <button type="button" id="melodyButton">Play mini melody ✨</button>
                </div>
                <p class="guitar-status" id="guitarStatus">Pick a string or try a chord!</p>
            </div>
        </section>

        <div class="right-column">
            <section class="panel">
                <div class="section-head">
                    <div class="icon">🪞</div>
                    <h2>A little about me</h2>
                </div>
                <p class="about-text">
                    {{ profile.about or "This is your space to share your personality, your story, and the little things that make you who you are." }}
                </p>
            </section>

            <section class="panel">
                <div class="section-head">
                    <div class="icon">🌟</div>
                    <h2>Dreams & goals</h2>
                </div>
                <div class="goal-card">
                    <strong>One day, I hope to...</strong><br>
                    {{ profile.goal or "Write about your dreams, what you want to achieve, or the person you want to become." }}
                </div>
            </section>

            <section class="panel edit-panel">
                <h2>✎ Make this page yours</h2>
                <div class="hint">Fill in your details, then press save to update your little corner.</div>
                <form method="POST">
                    <label for="name">NAME / NICKNAME</label>
                    <input id="name" name="name" value="{{ profile.name }}" placeholder="What should people call you?" required>

                    <label for="course">COURSE & SCHOOL</label>
                    <input id="course" name="course" value="{{ profile.course }}" placeholder="Your course and school">

                    <label for="about">MY STORY</label>
                    <textarea id="about" name="about" placeholder="Tell visitors a little about yourself...">{{ profile.about }}</textarea>

                    <label for="hobbies">HOBBIES (separate with commas)</label>
                    <input id="hobbies" name="hobbies" value="{{ profile.hobbies }}" placeholder="Music, drawing, movies...">

                    <label for="goal">MY DREAM / GOAL</label>
                    <textarea id="goal" name="goal" placeholder="What are you working toward?">{{ profile.goal }}</textarea>

                    <button type="submit">Save my little corner ♡</button>
                </form>
            </section>
        </div>
    </main>

    <footer class="footer">MADE WITH A LITTLE CREATIVITY & LOTS OF DREAMS ✧</footer>

<script>
(() => {
    let audioContext;

    const noteFrequencies = {
        "E2": 82.41, "A2": 110.00, "D3": 146.83,
        "G3": 196.00, "B3": 246.94, "E4": 329.63
    };

    const chords = {
        C:  [130.81, 164.81, 196.00, 261.63, 329.63],
        G:  [98.00, 146.83, 196.00, 246.94, 392.00],
        Am: [110.00, 164.81, 220.00, 261.63, 329.63],
        F:  [87.31, 130.81, 174.61, 261.63, 349.23],
        Em: [82.41, 123.47, 164.81, 196.00, 246.94]
    };

    function getAudio() {
        if (!audioContext) {
            const AudioContextClass = window.AudioContext || window.webkitAudioContext;
            if (!AudioContextClass) {
                document.getElementById("guitarStatus").textContent =
                    "Your browser does not support audio playback.";
                return null;
            }
            audioContext = new AudioContextClass();
        }
        if (audioContext.state === "suspended") audioContext.resume();
        return audioContext;
    }

    function playNote(frequency, delay = 0) {
        const ctx = getAudio();
        if (!ctx) return;

        const start = ctx.currentTime + delay;
        const duration = 1.15;
        const oscillator = ctx.createOscillator();
        const overtone = ctx.createOscillator();
        const gain = ctx.createGain();
        const overtoneGain = ctx.createGain();

        oscillator.type = "triangle";
        oscillator.frequency.setValueAtTime(frequency, start);
        overtone.type = "sine";
        overtone.frequency.setValueAtTime(frequency * 2.01, start);

        gain.gain.setValueAtTime(0.0001, start);
        gain.gain.exponentialRampToValueAtTime(0.22, start + 0.012);
        gain.gain.exponentialRampToValueAtTime(0.0001, start + duration);

        overtoneGain.gain.setValueAtTime(0.0001, start);
        overtoneGain.gain.exponentialRampToValueAtTime(0.035, start + 0.01);
        overtoneGain.gain.exponentialRampToValueAtTime(0.0001, start + 0.45);

        oscillator.connect(gain);
        gain.connect(ctx.destination);
        overtone.connect(overtoneGain);
        overtoneGain.connect(ctx.destination);

        oscillator.start(start);
        overtone.start(start);
        oscillator.stop(start + duration);
        overtone.stop(start + 0.5);
    }

    const status = document.getElementById("guitarStatus");

    document.querySelectorAll(".string").forEach(button => {
        button.addEventListener("click", () => {
            const note = button.dataset.note;
            playNote(noteFrequencies[note]);
            status.textContent = "Playing the " + note + " string 🎵";
        });
    });

    document.getElementById("strumButton").addEventListener("click", () => {
        const chordName = document.getElementById("chordSelect").value;
        chords[chordName].forEach((frequency, index) => playNote(frequency, index * 0.085));
        status.textContent = "Strumming " + chordName + " chord!";
    });

    document.getElementById("melodyButton").addEventListener("click", () => {
        // A short original melody made from notes, not a copyrighted song.
        const melody = [329.63, 392.00, 440.00, 392.00, 329.63, 293.66, 261.63];
        melody.forEach((frequency, index) => playNote(frequency, index * 0.32));
        status.textContent = "Playing a little original melody ✨";
    });
})();
</script>

</body>
</html>
"""

default_profile = {
    "name": "",
    "course": "",
    "about": "",
    "hobbies": "",
    "goal": ""
}

@app.route("/", methods=["GET", "POST"])
def home():
    profile = default_profile.copy()

    if request.method == "POST":
        for field in profile:
            profile[field] = request.form.get(field, "").strip()

    hobbies = [item.strip() for item in profile["hobbies"].split(",") if item.strip()]
    return render_template_string(PAGE, profile=profile, hobbies=hobbies)

if __name__ == "__main__":
    app.run(debug=True)
