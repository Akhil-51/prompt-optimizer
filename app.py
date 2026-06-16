import streamlit as st
import os
import json
from langchain_groq import ChatGroq

# ---- CONFIG ----
GROQ_API_KEY =GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "your-groq-api-key-here")

# ---- PAGE SETUP ----
st.set_page_config(page_title="PromptOS", page_icon="⚡", layout="wide")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    * { margin: 0; padding: 0; box-sizing: border-box; }

    .stApp {
        background: #080d1a;
        color: #e2e8f0;
        font-family: 'Inter', sans-serif;
    }

    /* ---- ANIMATED BACKGROUND ---- */
    .bg-gradient {
        position: fixed;
        top: 0; left: 0;
        width: 100%; height: 100%;
        background:
            radial-gradient(ellipse at 20% 50%, rgba(56, 189, 248, 0.04) 0%, transparent 50%),
            radial-gradient(ellipse at 80% 20%, rgba(99, 102, 241, 0.05) 0%, transparent 50%),
            radial-gradient(ellipse at 60% 80%, rgba(20, 184, 166, 0.04) 0%, transparent 50%);
        z-index: 0;
        pointer-events: none;
    }

    /* ---- HERO ---- */
    .hero-wrap {
        position: relative;
        z-index: 10;
        padding: 4rem 2rem 2rem 2rem;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 3rem;
    }

    .hero-left {
        flex: 1;
        max-width: 55%;
    }

    .hero-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        background: rgba(56, 189, 248, 0.08);
        border: 1px solid rgba(56, 189, 248, 0.2);
        border-radius: 50px;
        padding: 0.4rem 1rem;
        font-size: 0.8rem;
        color: #38bdf8;
        letter-spacing: 1px;
        margin-bottom: 1.5rem;
    }

    .hero-title {
        font-size: 4rem;
        font-weight: 700;
        line-height: 1.1;
        margin-bottom: 1rem;
        color: #f1f5f9;
    }

    .hero-title span {
        color: #38bdf8;
    }

    .hero-desc {
        color: #64748b;
        font-size: 1rem;
        line-height: 1.7;
        max-width: 480px;
        margin-bottom: 2rem;
    }

    /* ---- STACKED CARDS (Devin style) ---- */
    .hero-right {
        flex: 1;
        position: relative;
        height: 380px;
        max-width: 420px;
    }

    .stack-card {
        position: absolute;
        width: 100%;
        background: linear-gradient(135deg, #0f172a, #1e293b);
        border: 1px solid rgba(56, 189, 248, 0.15);
        border-radius: 16px;
        padding: 1.5rem;
        backdrop-filter: blur(10px);
    }

    .stack-card-3 {
        top: 40px; left: 30px;
        opacity: 0.3;
        transform: rotate(-4deg) scale(0.92);
        background: linear-gradient(135deg, #0d1526, #162032);
    }

    .stack-card-2 {
        top: 20px; left: 15px;
        opacity: 0.6;
        transform: rotate(-2deg) scale(0.96);
        background: linear-gradient(135deg, #0f172a, #1a2742);
    }

    .stack-card-1 {
        top: 0; left: 0;
        opacity: 1;
        transform: rotate(0deg) scale(1);
        box-shadow: 0 25px 60px rgba(0, 0, 0, 0.5), 0 0 0 1px rgba(56, 189, 248, 0.1);
        animation: cardFloat 4s ease-in-out infinite;
    }

    @keyframes cardFloat {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-8px); }
    }

    .card-header {
        display: flex;
        align-items: center;
        gap: 0.6rem;
        margin-bottom: 1.2rem;
        padding-bottom: 0.8rem;
        border-bottom: 1px solid rgba(255,255,255,0.06);
    }

    .card-dot {
        width: 8px; height: 8px;
        border-radius: 50%;
        background: #38bdf8;
        box-shadow: 0 0 8px rgba(56, 189, 248, 0.6);
        animation: dotPulse 2s ease-in-out infinite;
    }

    @keyframes dotPulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.4; }
    }

    .card-title-text {
        font-size: 0.85rem;
        font-weight: 600;
        color: #94a3b8;
        letter-spacing: 0.5px;
    }

    .card-step {
        display: flex;
        align-items: flex-start;
        gap: 0.8rem;
        margin-bottom: 0.8rem;
    }

    .step-num {
        width: 22px; height: 22px;
        border-radius: 6px;
        background: rgba(56, 189, 248, 0.1);
        border: 1px solid rgba(56, 189, 248, 0.2);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 0.7rem;
        font-weight: 600;
        color: #38bdf8;
        flex-shrink: 0;
        margin-top: 2px;
    }

    .step-text {
        font-size: 0.85rem;
        color: #94a3b8;
        line-height: 1.5;
    }

    .step-text strong {
        color: #e2e8f0;
        font-weight: 500;
    }

    /* ---- MAIN CONTENT ---- */
    .main-content {
        position: relative;
        z-index: 10;
        padding: 0 2rem 3rem 2rem;
    }

    /* ---- SECTION DIVIDER ---- */
    .section-divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(56,189,248,0.2), transparent);
        margin: 2rem 0;
    }

    /* ---- INPUT CARDS ---- */
    .input-card {
        background: linear-gradient(135deg, #0f172a, #111827);
        border: 1px solid rgba(255,255,255,0.06);
        border-radius: 16px;
        padding: 1.5rem;
        transition: all 0.3s ease;
    }

    .input-card:hover {
        border-color: rgba(56, 189, 248, 0.2);
        box-shadow: 0 0 30px rgba(56, 189, 248, 0.04);
    }

    .section-label {
        font-size: 0.7rem;
        font-weight: 600;
        letter-spacing: 2px;
        text-transform: uppercase;
        color: #38bdf8;
        margin-bottom: 0.5rem;
        opacity: 0.7;
    }

    /* ---- RESULT CARDS ---- */
    .winner-wrap {
        background: linear-gradient(135deg, #0c1f2e, #0f172a);
        border: 1px solid rgba(56, 189, 248, 0.3);
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 0 50px rgba(56, 189, 248, 0.06);
        animation: winnerGlow 3s ease-in-out infinite;
        margin-bottom: 1.5rem;
    }

    @keyframes winnerGlow {
        0%, 100% { box-shadow: 0 0 50px rgba(56, 189, 248, 0.06); }
        50% { box-shadow: 0 0 80px rgba(56, 189, 248, 0.12); }
    }

    .winner-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        background: rgba(56, 189, 248, 0.1);
        border: 1px solid rgba(56, 189, 248, 0.3);
        border-radius: 50px;
        padding: 0.3rem 0.8rem;
        font-size: 0.7rem;
        font-weight: 600;
        color: #38bdf8;
        letter-spacing: 1px;
        margin-bottom: 1rem;
    }

    .winner-text {
        font-size: 1rem;
        line-height: 1.8;
        color: #e2e8f0;
        margin-bottom: 1rem;
    }

    .winner-feedback {
        font-size: 0.85rem;
        color: #475569;
        font-style: italic;
        padding-top: 1rem;
        border-top: 1px solid rgba(255,255,255,0.05);
    }

    /* ---- VARIANT CARDS ---- */
    .variant-wrap {
        background: linear-gradient(135deg, #0d1526, #0f172a);
        border: 1px solid rgba(255,255,255,0.05);
        border-radius: 14px;
        padding: 1.2rem 1.5rem;
        margin-bottom: 0.8rem;
        transition: all 0.3s ease;
    }

    .variant-wrap:hover {
        border-color: rgba(56, 189, 248, 0.15);
        transform: translateX(4px);
        box-shadow: -4px 0 20px rgba(56, 189, 248, 0.05);
    }

    .variant-wrap.is-winner {
        border-color: rgba(56, 189, 248, 0.25);
        background: linear-gradient(135deg, #0c1f2e, #0f172a);
    }

    /* ---- SCORE BAR ---- */
    .score-bar-bg {
        background: rgba(255,255,255,0.04);
        border-radius: 4px;
        height: 4px;
        margin: 0.6rem 0 1rem 0;
        overflow: hidden;
    }

    .score-bar-fill {
        height: 100%;
        background: linear-gradient(90deg, #1d4ed8, #38bdf8);
        border-radius: 4px;
    }

    /* ---- MINI SCORE PILLS ---- */
    .score-pill {
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.05);
        border-radius: 8px;
        padding: 0.5rem;
        text-align: center;
        transition: all 0.2s ease;
    }

    .score-pill:hover {
        background: rgba(56, 189, 248, 0.05);
        border-color: rgba(56, 189, 248, 0.15);
        transform: translateY(-2px);
    }

    /* ---- INPUTS ---- */
    .stTextArea textarea {
        background: rgba(255,255,255,0.02) !important;
        border: 1px solid rgba(255,255,255,0.07) !important;
        border-radius: 10px !important;
        color: #e2e8f0 !important;
        font-family: 'Inter', sans-serif !important;
        font-size: 0.9rem !important;
    }

    .stTextArea textarea:focus {
        border-color: rgba(56, 189, 248, 0.3) !important;
        box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.06) !important;
    }

    /* ---- BUTTON ---- */
    .stButton button {
        background: linear-gradient(135deg, #1d4ed8, #0ea5e9) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        font-family: 'Inter', sans-serif !important;
        font-weight: 600 !important;
        font-size: 0.9rem !important;
        letter-spacing: 0.5px !important;
        padding: 0.7rem 2rem !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(14, 165, 233, 0.25) !important;
    }

    .stButton button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 25px rgba(14, 165, 233, 0.4) !important;
    }

    /* ---- SIDEBAR ---- */
    section[data-testid="stSidebar"] {
        background: #060b18 !important;
        border-right: 1px solid rgba(56, 189, 248, 0.06) !important;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>

<div class="bg-gradient"></div>

<!-- THREE.JS 3D SCENE -->
<canvas id="three-canvas" style="position:fixed;top:0;left:0;width:100%;height:100%;z-index:1;pointer-events:none;"></canvas>

<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<script>
(function() {
    const canvas = document.getElementById('three-canvas');
    if (!canvas) return;

    const renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true });
    renderer.setSize(window.innerWidth, window.innerHeight);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));

    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(60, window.innerWidth/window.innerHeight, 0.1, 100);
    camera.position.set(0, 0, 10);

    // ---- GLOWING TORUS KNOT ----
    const torusKnotGeo = new THREE.TorusKnotGeometry(2, 0.4, 200, 20);
    const torusKnotMat = new THREE.MeshBasicMaterial({
        color: 0x38bdf8,
        wireframe: true,
        opacity: 0.06,
        transparent: true
    });
    const torusKnot = new THREE.Mesh(torusKnotGeo, torusKnotMat);
    torusKnot.position.set(7, 1, -5);
    scene.add(torusKnot);

    // ---- ICOSAHEDRON ----
    const icoGeo = new THREE.IcosahedronGeometry(1.5, 1);
    const icoMat = new THREE.MeshBasicMaterial({
        color: 0x6366f1,
        wireframe: true,
        opacity: 0.07,
        transparent: true
    });
    const ico = new THREE.Mesh(icoGeo, icoMat);
    ico.position.set(-7, 2, -3);
    scene.add(ico);

    // ---- OCTAHEDRON ----
    const octaGeo = new THREE.OctahedronGeometry(1.2);
    const octaMat = new THREE.MeshBasicMaterial({
        color: 0x14b8a6,
        wireframe: true,
        opacity: 0.07,
        transparent: true
    });
    const octa = new THREE.Mesh(octaGeo, octaMat);
    octa.position.set(0, -5, -2);
    scene.add(octa);

    // ---- DODECAHEDRON ----
    const dodecaGeo = new THREE.DodecahedronGeometry(1);
    const dodecaMat = new THREE.MeshBasicMaterial({
        color: 0x38bdf8,
        wireframe: true,
        opacity: 0.05,
        transparent: true
    });
    const dodeca = new THREE.Mesh(dodecaGeo, dodecaMat);
    dodeca.position.set(-4, -3, -4);
    scene.add(dodeca);

    // ---- RING ----
    const ringGeo = new THREE.TorusGeometry(2, 0.05, 16, 100);
    const ringMat = new THREE.MeshBasicMaterial({
        color: 0x38bdf8,
        opacity: 0.08,
        transparent: true
    });
    const ring1 = new THREE.Mesh(ringGeo, ringMat);
    ring1.position.set(4, -2, -3);
    ring1.rotation.x = Math.PI / 3;
    scene.add(ring1);

    const ring2 = new THREE.Mesh(
        new THREE.TorusGeometry(1.5, 0.04, 16, 100),
        new THREE.MeshBasicMaterial({ color: 0x6366f1, opacity: 0.06, transparent: true })
    );
    ring2.position.set(4, -2, -3);
    ring2.rotation.y = Math.PI / 3;
    scene.add(ring2);

    // ---- FLOATING PARTICLES ----
    const particleGeo = new THREE.BufferGeometry();
    const count = 2500;
    const pos = new Float32Array(count * 3);
    const sizes = new Float32Array(count);
    for (let i = 0; i < count; i++) {
        pos[i*3] = (Math.random()-0.5) * 40;
        pos[i*3+1] = (Math.random()-0.5) * 40;
        pos[i*3+2] = (Math.random()-0.5) * 20;
        sizes[i] = Math.random() * 0.05 + 0.01;
    }
    particleGeo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    const particleMat = new THREE.PointsMaterial({
        color: 0x38bdf8,
        size: 0.03,
        transparent: true,
        opacity: 0.3
    });
    const particles = new THREE.Points(particleGeo, particleMat);
    scene.add(particles);

    // ---- GRID ----
    const gridHelper = new THREE.GridHelper(60, 40, 0x0f2744, 0x0a1a33);
    gridHelper.position.y = -8;
    scene.add(gridHelper);

    // ---- CONNECTING LINES ----
    const lineMat = new THREE.LineBasicMaterial({ color: 0x38bdf8, opacity: 0.04, transparent: true });
    const linePoints = [
        new THREE.Vector3(-7, 2, -3),
        new THREE.Vector3(0, -5, -2),
        new THREE.Vector3(7, 1, -5),
        new THREE.Vector3(-4, -3, -4),
        new THREE.Vector3(-7, 2, -3),
    ];
    const lineGeo = new THREE.BufferGeometry().setFromPoints(linePoints);
    const line = new THREE.Line(lineGeo, lineMat);
    scene.add(line);

    // ---- CURSOR GLOW ----
    const cursorGlow = document.createElement('div');
    cursorGlow.style.cssText = `
        position: fixed;
        width: 400px;
        height: 400px;
        border-radius: 50%;
        background: radial-gradient(circle, rgba(56,189,248,0.06) 0%, transparent 70%);
        pointer-events: none;
        z-index: 2;
        transform: translate(-50%, -50%);
        transition: all 0.15s ease;
    `;
    document.body.appendChild(cursorGlow);

    // ---- MOUSE TRACKING ----
    let mouseX = 0, mouseY = 0;
    let targetX = 0, targetY = 0;

    document.addEventListener('mousemove', e => {
        mouseX = (e.clientX / window.innerWidth - 0.5);
        mouseY = (e.clientY / window.innerHeight - 0.5);
        cursorGlow.style.left = e.clientX + 'px';
        cursorGlow.style.top = e.clientY + 'px';
    });

    // ---- SCROLL EFFECT ----
    let scrollY = 0;
    window.addEventListener('scroll', () => { scrollY = window.scrollY; });

    // ---- ANIMATE ----
    let t = 0;
    function animate() {
        requestAnimationFrame(animate);
        t += 0.005;

        // Rotate shapes
        torusKnot.rotation.x += 0.004;
        torusKnot.rotation.y += 0.006;

        ico.rotation.x += 0.005;
        ico.rotation.z += 0.004;

        octa.rotation.y += 0.007;
        octa.rotation.x += 0.005;

        dodeca.rotation.x += 0.004;
        dodeca.rotation.y += 0.006;

        ring1.rotation.z += 0.003;
        ring2.rotation.x += 0.004;

        // Floating
        torusKnot.position.y = 1 + Math.sin(t) * 0.6;
        ico.position.y = 2 + Math.sin(t + 1.5) * 0.5;
        octa.position.y = -5 + Math.sin(t + 3) * 0.4;
        dodeca.position.y = -3 + Math.sin(t + 2) * 0.5;
        ring1.position.y = -2 + Math.sin(t + 0.5) * 0.3;
        ring2.position.y = -2 + Math.sin(t + 0.5) * 0.3;

        // Mouse parallax
        targetX += (mouseX * 2 - targetX) * 0.04;
        targetY += (-mouseY * 1.5 - targetY) * 0.04;
        camera.position.x = targetX;
        camera.position.y = targetY - scrollY * 0.002;
        camera.lookAt(scene.position);

        // Particle drift
        particles.rotation.y += 0.0001;
        particles.rotation.x += 0.00005;

        renderer.render(scene, camera);
    }
    animate();

    window.addEventListener('resize', () => {
        camera.aspect = window.innerWidth/window.innerHeight;
        camera.updateProjectionMatrix();
        renderer.setSize(window.innerWidth, window.innerHeight);
    });
})();
</script>
""", unsafe_allow_html=True)

# ---- SESSION STATE ----
if "results" not in st.session_state:
    st.session_state.results = None
if "best" not in st.session_state:
    st.session_state.best = None

# ---- LLM ----
llm = ChatGroq(groq_api_key=GROQ_API_KEY, model_name="llama-3.3-70b-versatile", temperature=0.7)
judge_llm = ChatGroq(groq_api_key=GROQ_API_KEY, model_name="llama-3.3-70b-versatile", temperature=0.1)

# ---- SIDEBAR ----
with st.sidebar:
    st.markdown('<p class="section-label">PromptOS</p>', unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("**How it works**")
    st.markdown("① Enter your task")
    st.markdown("② Write initial prompt")
    st.markdown("③ AI generates 5 variants")
    st.markdown("④ Each variant is tested")
    st.markdown("⑤ Judge AI scores them")
    st.markdown("⑥ Best prompt wins")
    st.markdown("---")
    st.markdown("**Powered by**")
    st.markdown("LLaMA 3.3 70B · Groq API")
    st.markdown("LLM-as-a-Judge")
    st.markdown("Automated Evaluation")
    st.markdown("---")
    if st.button("↺ Reset", use_container_width=True):
        st.session_state.results = None
        st.session_state.best = None
        st.rerun()

# ---- HERO SECTION ----
st.markdown("""
<div class="hero-wrap">
    <div class="hero-left">
        <div class="hero-badge">⚡ AI-Powered · LLM-as-a-Judge</div>
        <div class="hero-title">
            PromptOS<br>
            <span>is your prompt</span><br>
            engineer
        </div>
        <div class="hero-desc">
            Enter any task and initial prompt. Our AI generates 5 optimized variants,
            tests each one, and uses a judge model to score and rank them — giving you
            the best possible prompt automatically.
        </div>
    </div>
    <div class="hero-right">
        <div class="stack-card stack-card-3">
            <div class="card-header">
                <div class="card-dot"></div>
                <div class="card-title-text">Variant 3</div>
            </div>
            <div style="height:80px;background:rgba(255,255,255,0.02);border-radius:8px;"></div>
        </div>
        <div class="stack-card stack-card-2">
            <div class="card-header">
                <div class="card-dot"></div>
                <div class="card-title-text">Variant 2</div>
            </div>
            <div style="height:80px;background:rgba(255,255,255,0.02);border-radius:8px;"></div>
        </div>
        <div class="stack-card stack-card-1">
            <div class="card-header">
                <div class="card-dot" style="background:#34d399;box-shadow:0 0 8px rgba(52,211,153,0.6)"></div>
                <div class="card-title-text">Best Prompt — Score 9.2/10</div>
            </div>
            <div class="card-step">
                <div class="step-num">1</div>
                <div class="step-text"><strong>Role assigned</strong> — Acts as domain expert</div>
            </div>
            <div class="card-step">
                <div class="step-num">2</div>
                <div class="step-text"><strong>Chain-of-thought</strong> — Step by step reasoning</div>
            </div>
            <div class="card-step">
                <div class="step-num">3</div>
                <div class="step-text"><strong>Output format</strong> — Structured and clear</div>
            </div>
            <div class="card-step">
                <div class="step-num">4</div>
                <div class="step-text"><strong>Constraints added</strong> — Focused and precise</div>
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ---- MAIN CONTENT ----
st.markdown('<div class="main-content">', unsafe_allow_html=True)
st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

# ---- INPUT SECTION ----
if st.session_state.results is None:
    col1, col2 = st.columns(2, gap="large")
    with col1:
        st.markdown('<p class="section-label">01 — Task Description</p>', unsafe_allow_html=True)
        task = st.text_area("", placeholder="Describe what you want the AI to do...\n\ne.g. Summarize a research paper in simple terms for a student", height=150, key="task")
    with col2:
        st.markdown('<p class="section-label">02 — Your Initial Prompt</p>', unsafe_allow_html=True)
        initial_prompt = st.text_area("", placeholder="Write your starting prompt here...\n\ne.g. Summarize this paper: {text}", height=150, key="prompt")

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("⚡  Optimize My Prompt", use_container_width=True):
        if task and initial_prompt:

            # STEP 1: Generate variants
            with st.spinner("Generating 5 optimized prompt variants..."):
                variant_prompt = f"""You are an expert prompt engineer. Given a task and initial prompt, generate exactly 5 improved variants.

Task: {task}
Initial Prompt: {initial_prompt}

Generate 5 variants:
- Variant 1: Add specific clear instructions
- Variant 2: Role-play as an expert
- Variant 3: Add chain-of-thought reasoning
- Variant 4: Specify exact output format
- Variant 5: Combine all best techniques

Return ONLY a JSON array:
["variant1", "variant2", "variant3", "variant4", "variant5"]
No extra text."""

                resp = llm.invoke(variant_prompt)
                raw = resp.content.strip()
                if "```" in raw:
                    raw = raw.split("```")[1]
                    if raw.startswith("json"): raw = raw[4:]
                variants = json.loads(raw.strip())

            # STEP 2: Test + score each
            results = []
            for i, variant in enumerate(variants):
                with st.spinner(f"Testing variant {i+1} of 5..."):
                    test_resp = llm.invoke(f"{variant}\n\nDemonstrate with a realistic example output.")
                    sample_output = test_resp.content.strip()

                    judge_prompt = f"""You are an expert prompt evaluator. Score this prompt 1-10.

Task: {task}
Prompt: {variant}
Output: {sample_output}

Score criteria (each /2): clarity, specificity, effectiveness, structure, creativity

Return ONLY JSON:
{{"score": 8.5, "clarity": 1.8, "specificity": 1.7, "effectiveness": 1.6, "structure": 1.7, "creativity": 1.7, "feedback": "one line feedback"}}"""

                    judge_resp = judge_llm.invoke(judge_prompt)
                    jraw = judge_resp.content.strip()
                    if "```" in jraw:
                        jraw = jraw.split("```")[1]
                        if jraw.startswith("json"): jraw = jraw[4:]
                    scores = json.loads(jraw.strip())
                    results.append({"variant": variant, "output": sample_output, "scores": scores})

            st.session_state.results = results
            st.session_state.best = max(results, key=lambda x: x["scores"]["score"])
            st.rerun()
        else:
            st.warning("Please fill in both fields!")

# ---- RESULTS ----
if st.session_state.results:
    results = st.session_state.results
    best = st.session_state.best

    # Winner
    st.markdown('<p class="section-label">Best Prompt</p>', unsafe_allow_html=True)
    st.markdown(f"""
    <div class="winner-wrap">
        <div class="winner-badge">✦ WINNER · {best["scores"]["score"]} / 10</div>
        <div class="winner-text">{best["variant"]}</div>
        <div class="winner-feedback">"{best["scores"]["feedback"]}"</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

    # All variants
    st.markdown('<p class="section-label">All Variants — Ranked</p>', unsafe_allow_html=True)

    sorted_results = sorted(enumerate(results), key=lambda x: x[1]["scores"]["score"], reverse=True)

    for rank, (i, r) in enumerate(sorted_results):
        score = r["scores"]["score"]
        is_best = r == best
        winner_class = "is-winner" if is_best else ""
        badge = "  ✦" if is_best else ""

        st.markdown(f"""
        <div class="variant-wrap {winner_class}">
            <div style="display:flex;justify-content:space-between;align-items:center">
                <div>
                    <span style="font-size:0.7rem;font-weight:600;letter-spacing:2px;color:#38bdf8;opacity:0.6">
                        VARIANT {i+1}{badge}
                    </span>
                </div>
                <span style="font-size:1.1rem;font-weight:700;color:#e2e8f0">
                    {score}<span style="color:#334155;font-size:0.8rem">/10</span>
                </span>
            </div>
            <div class="score-bar-bg">
                <div class="score-bar-fill" style="width:{score*10}%"></div>
            </div>
            <div style="color:#475569;font-size:0.85rem;line-height:1.6;margin-bottom:1rem">{r["variant"][:200]}...</div>
            <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:0.4rem">
                <div class="score-pill">
                    <div style="font-size:0.6rem;color:#334155;letter-spacing:1px;text-transform:uppercase">Clarity</div>
                    <div style="font-size:0.9rem;font-weight:600;color:#e2e8f0;margin-top:0.2rem">{r["scores"].get("clarity",0)}</div>
                </div>
                <div class="score-pill">
                    <div style="font-size:0.6rem;color:#334155;letter-spacing:1px;text-transform:uppercase">Specific</div>
                    <div style="font-size:0.9rem;font-weight:600;color:#e2e8f0;margin-top:0.2rem">{r["scores"].get("specificity",0)}</div>
                </div>
                <div class="score-pill">
                    <div style="font-size:0.6rem;color:#334155;letter-spacing:1px;text-transform:uppercase">Effect</div>
                    <div style="font-size:0.9rem;font-weight:600;color:#e2e8f0;margin-top:0.2rem">{r["scores"].get("effectiveness",0)}</div>
                </div>
                <div class="score-pill">
                    <div style="font-size:0.6rem;color:#334155;letter-spacing:1px;text-transform:uppercase">Struct</div>
                    <div style="font-size:0.9rem;font-weight:600;color:#e2e8f0;margin-top:0.2rem">{r["scores"].get("structure",0)}</div>
                </div>
                <div class="score-pill">
                    <div style="font-size:0.6rem;color:#334155;letter-spacing:1px;text-transform:uppercase">Creative</div>
                    <div style="font-size:0.9rem;font-weight:600;color:#e2e8f0;margin-top:0.2rem">{r["scores"].get("creativity",0)}</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

    # Sample outputs
    st.markdown('<p class="section-label">Sample Outputs</p>', unsafe_allow_html=True)
    for i, r in enumerate(results):
        with st.expander(f"Variant {i+1}  ·  Score {r['scores']['score']}/10"):
            st.write(r["output"])

st.markdown('</div>', unsafe_allow_html=True)