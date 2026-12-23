#!/usr/bin/env python3
"""Build Mahmuda Akter Sristy's portfolio site.

All content lives in the CONTENT section below. Run:

    python3 build.py            # writes dist/index.html and dist/img/*
    python3 build.py --serve    # builds, then serves dist/ at http://localhost:8000

Needs Python 3.8+ and Pillow (pip install pillow) for image resizing.
"""
import html
import http.server
import pathlib
import shutil
import socketserver
import sys

from PIL import Image, ImageOps

ROOT = pathlib.Path(__file__).resolve().parent
SRC, PHOTOS, DIST = ROOT / "src", ROOT / "photos", ROOT / "dist"
e = html.escape

# --------------------------------------------------------------------------
# CONTENT
# --------------------------------------------------------------------------
NAME = "Mahmuda Akter Sristy"
EMAIL = "msristy221447@bscse.uiu.ac.bd"
GITHUB = "https://github.com/MSristy"
LINKEDIN = "https://www.linkedin.com/in/mahmuda-sristy-942a03386"
FACEBOOK = "https://www.facebook.com/mahmudaakter.sristy"
SCHOLAR = "https://scholar.google.com/citations?user=Li_FCj8AAAAJ&hl=en"
ORCID = "https://orcid.org/0009-0004-1132-506X"
HOME_TOWN = "Dhaka-1206, Bangladesh"

# Gradients used for cards and tiles
G = {
    "lilac": "linear-gradient(135deg,var(--lilac),var(--peri))",
    "peach": "linear-gradient(135deg,var(--peach),#ffd2b8)",
    "lime": "linear-gradient(135deg,var(--lime),var(--mint))",
    "sky": "linear-gradient(135deg,var(--sky),#e2fbff)",
    "blue": "linear-gradient(135deg,#c3d7fd,#ebc5fc)",
}

ICONS = {
    "eval": '<path d="M4 19V5M4 19h16"/><path d="m7 15 4-4 3 3 5-6"/>',
    "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12Z"/><circle cx="12" cy="12" r="3"/>',
    "rag": '<circle cx="11" cy="11" r="6"/><path d="m20 20-4.3-4.3"/><path d="M8.5 11h5M11 8.5v5"/>',
    "vlm": '<rect x="3" y="5" width="18" height="14" rx="3"/><circle cx="9" cy="10" r="1.6"/><path d="m21 16-5-5-8 8"/>',
    "lang": '<path d="M4 5h9M8.5 3v2M6 5c1 4 4 7 7 8M11 5c-1 4-4 7-7 8"/><path d="m13 20 4-9 4 9M14.5 17h5"/>',
    "med": '<path d="M12 21s-8-4.5-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 6.5-8 11-8 11Z"/><path d="M9 11h6M12 8v6"/>',
    "lock": '<rect x="4" y="10" width="16" height="11" rx="3"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
    "phy": '<circle cx="12" cy="12" r="2"/><ellipse cx="12" cy="12" rx="10" ry="4"/><ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(120 12 12)"/>',
    "paper": '<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 13h7M9 17h7"/>',
    "cap": '<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5M22 9v6"/>',
    "map": '<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
    "film": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 4v16M17 4v16M3 9h4M3 15h4M17 9h4M17 15h4"/>',
    "book": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5M19 19v2H6"/>',
    "compass": '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
}


def svg(k):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[k]}</svg>'


INTERESTS = [
    ("lilac", "eval", "LLM evaluation & interpretability", "Understanding where and why language models fail."),
    ("peach", "rag", "Retrieval-augmented generation", "Grounding answers in evidence and calibrating refusals."),
    ("sky", "vlm", "Vision-language models", "Models that reason jointly over images and text."),
    ("lime", "lang", "Low-resource & multilingual NLP", "Better language technology for Bangla and beyond."),
    ("blue", "med", "Medical & biomedical AI", "Clinical reasoning, scribing and biomedical discovery."),
    ("lilac", "lock", "Privacy-preserving ML", "Federated learning that keeps patient data local."),
    ("peach", "phy", "Physics-informed learning", "Neural networks that respect physical laws."),
    ("sky", "eye", "Computer vision", "Detection and segmentation with YOLO and beyond."),
]

JOBS = [
    ("28 Jul 2026 – now", "Research Assistant", "Institute for Advanced Research (IAR), UIU", [
        "Working on SAP-DPO (Self-Attributed Provenance Direct Preference Optimization) to improve refusal calibration in retrieval-augmented language models, supervised by Nahid Hossain.",
        "Investigating how models can tell harmful user queries apart from safety-sensitive retrieved contexts, cutting unnecessary refusals while keeping safe behaviour.",
        "Developing provenance attribution and causal verification with attention analysis, input ablation and conformal calibration.",
        "Designing a medical RAG benchmark from clinical guidelines to evaluate over-refusal, refusal calibration and reliability."]),
    ("10 Aug 2026 – now", "Early Career Researcher (ECR-1C)", "CHI Lab, ICRI-STE · Islamabad, Pakistan", [
        "Early Career Researcher and Academic & Clinical Collaborator at the Computational Healthcare Intelligence Lab (CHI Lab), ICRI-STE, working on oncology (pancreatic cancer) alongside NLP.",
        "Concept note (Call 2026–27): “Predicting Second Recurrence of Pancreatic Ductal Adenocarcinoma Using Tumor Genomics in a South Asian Cohort: An Explainable Multimodal Framework”, under Project Director Dr. Didar Murad.",
        "Approach: map primary and first-recurrence tumour genomics onto a STRING gene network for graph neural networks, then compare clinical, GNN and CT-radiomics models, with death treated as a competing risk.",
        "NLP extension: extracting recurrence episodes, treatment and follow-up dates from clinical notes, and testing whether NCBI gene descriptions improve graph features.",
        "Key focus: advancing the industrial research journey and strengthening research pitching."]),
    ("2026", "Research Associate (Internship)", "AIMScribe, HEAT Project, UIU", [
        "Worked on AIMScribe, a World Bank-funded automated medical scribing initiative led by Prof. Dr. Mohammad Nurul Huda and Prof. Dr. Khandaker Abdullah Al Mamun.",
        "Reviewed literature on AI medical scribing, clinical decision support and automated prescription generation.",
        "Designed a structured Clinical Knowledge Base (CKB) pipeline for clinical information integration and prescription support.",
        "Coordinated collection of doctor-patient audio from seven Aalo Clinics for Bengali clinical speech resources."]),
    ("2025", "Research Collaborator", "Pennsylvania State University Harrisburg, USA", [
        "Collaborated with Md. Faisal Kabir and Yucheng Wang on StagRAG, a stage-wise diagnostic framework for RAG failures in medical reasoning, published at IEEE BigData 2025.",
        "Organised course materials on large language models and generative AI for Prof. Kabir."]),
]

AREAS = [("all", "All"), ("llm", "LLMs & NLP"), ("rag", "RAG"), ("med", "Medical AI"),
         ("low", "Low-resource NLP"), ("phy", "Physics-informed & federated"), ("mm", "Multimodal")]

# authors may contain <b> for the portfolio owner, so they are trusted HTML
PUBS = [
    dict(g="lilac", s="Published", y="2025", a="rag med llm", tags=["RAG", "Medical QA", "Interpretability"],
         t="StagRAG: Explaining Where RAG Systems Go Wrong in Medical Reasoning",
         au="Y. Wang, M. A. Chowdhury, <b>M. A. Sristy</b>, M. F. Kabir",
         v="IEEE BigData 2025, Macau, pp. 8030–8039",
         d="A stage-wise diagnostic framework that locates RAG failures in medical reasoning across retrieval, reranking and generation.",
         link=("IEEE Xplore", "https://ieeexplore.ieee.org/document/11402407")),
    dict(g="peach", s="Preprint", y="2026", a="phy med", tags=["Federated learning", "PINNs", "Medical imaging"],
         t="Where Physics Meets Privacy: Federated PINNs for Privacy-Preserving Brain Tumor Biomechanical Modeling",
         au="<b>M. A. Sristy</b> (first author), M. A. Chowdhury, M. A. Meem, S. Ahamed, K. I. Subhan",
         v="arXiv:2607.26207",
         d="A federated physics-informed network across three simulated clinical sites that keeps MRI data local. It reaches 91.4% accuracy (pooled baseline 90.0%, AUC 0.985) and lifts pituitary tumour accuracy from 85.6% to 94.5%.",
         link=("arXiv", "https://arxiv.org/abs/2607.26207")),
    dict(g="lime", s="Thesis", y="2026", a="llm low", tags=["Multilingual NLP", "LLM evaluation"],
         t="How Much Does Decipherment Depend on the Reference Language? Evidence from Controlled Reference Removal",
         au="<b>M. A. Sristy</b> (first author), M. A. Chowdhury, S. R. Bappy, M. S. Akter",
         v="Undergraduate thesis, United International University",
         d="Paired experiments across 23 language models: 76.09% character recovery on the original panel, a 30.59-point drop when the correct reference is removed, and a selective acceptance strategy returning 29.41% of cases at 97.81% recovery.",
         link=("Read paper", "https://drive.google.com/file/d/194b2RutdbIJnbj2VwUzMYTLqzv4Dseku/view?usp=drive_link")),
    dict(g="sky", s="Manuscript", y="Under review", a="mm med rag", tags=["Multimodal", "Bioinformatics"],
         t="GeneSonic: Decoding Cancer Cell Identity through Audio Signal Processing and Biomedical Language Models",
         au="M. A. Chowdhury, <b>M. A. Sristy</b>, T. Monour, M. S. Hossain, S. Ahmmed, Ohidujjaman*",
         v="Manuscript",
         d="A multimodal scRNA-seq framework combining audio signal processing, PubMedBERT and SigLIP, evaluated on 97,521 cells across five cancer types (silhouette 0.1724, 78.3% RAG-grounded annotation agreement).",
         link=("Read paper", "https://drive.google.com/file/d/1dX8qJ46FOux6BpTENBGbiU0Zv2qe3fIB/view?usp=drive_link")),
    dict(g="blue", s="Manuscript", y="Under review", a="phy", tags=["PINNs", "Green AI"],
         t="PICFES: A Physics-Informed Framework for Hardware-Aware Carbon Estimation of Deep Learning Workloads",
         au="S. Ahamed, M. A. Meem, <b>M. A. Sristy</b>, M. A. Chowdhury, M. A. Shuvo, M. A. Islam, M. M. Islam*",
         v="Manuscript",
         d="Carbon estimation from GPU telemetry and physics-motivated hardware features on 60,000 workload runs: test MSE 0.028 versus 0.042 for a standard network, five-fold CV R² 0.9699.",
         link=("Read paper", "https://drive.google.com/file/d/1hgZ8YbnA5Zjc1NmtckRA0Far2i1DdmQq/view?usp=drive_link")),
    dict(g="peach", s="Research project", y="2025", a="low llm", tags=["Bangla NLP", "Datasets", "Fine-tuning"],
         t="BG-GRAM: A Bangla Grammar Dataset for Low-Resource Language Modeling",
         au="<b>M. A. Sristy</b> (first author), M. A. Chowdhury, M. A. Islam, S. Rahman",
         v="Completed research project",
         d="More than 24,000 Bangla grammar examples in QA and MCQ formats, used to fine-tune a 7B LLM with a two-stage approach.",
         link=None),
]

PROJECTS = [
    ("lime", "HealthyEats 2.0", "React Native · Node.js", "AI nutrition and fitness plans for diabetes, heart and kidney patients, with risk prediction, reminders, a Bangladeshi food database and a health chatbot.", "https://github.com/MSristy/HealthyEats2.0"),
    ("peach", "Pawsitive", "HTML · CSS · PHP · MySQL", "All-in-one pet adoption platform with veterinary services, rehoming, temporary housing, a shop and donations.", "https://github.com/MSristy/Updated-_Pawsitive"),
    ("lilac", "NestEase", "Nest.js · Next.js", "Home rental and swap platform with verified listings, service bookings, secure auth and modular REST APIs.", "https://github.com/MSristy/NestEase"),
    ("sky", "UIU Loan & Crowdfunding", "PHP · MySQL · JavaScript", "Borrowing, lending and crowdfunding for education, health, emergencies and women entrepreneurs.", "https://github.com/MSristy/EduLift"),
]

SKILLS = [
    ("LLMs & NLP", "Fine-tuning and evaluation, RAG, prompt engineering, BERT, LLaMA-2, GPT-4, Claude and Gemini APIs"),
    ("Machine learning", "Deep learning, federated learning, physics-informed networks, YOLO, image segmentation"),
    ("Programming", "Python, C, C++, Java, JavaScript, SQL, PHP, Node.js, LaTeX"),
    ("Data analysis", "Preprocessing, EDA, feature engineering, Matplotlib"),
    ("Tools", "Git and GitHub, Docker, RabbitMQ, virtualization"),
    ("Languages", "Bangla (native), English (fluent)"),
]

# About story, written from Sristy's own answers
STORY = [
    ("Why I love research",
     "What excites me most about research is the <mark>moment of discovery</mark>. Every project is a chance to find something new, and even a tiny idea can grow into something meaningful when you refine and optimize it step by step. That process pulls me in so completely that research never feels like counting hours. It feels like following my curiosity."),
    ("How it started",
     "My path into research began during my undergraduate years, when I worked on my first paper with <mark>Dr. Md. Faisal Kabir</mark>, Assistant Professor at Pennsylvania State University Harrisburg. That collaboration became StagRAG, published at IEEE BigData 2025, and it is where NLP and language models became my favourite area to work in."),
    ("Where I'm headed",
     "My next goal is to pursue an <mark>MSc and a PhD abroad</mark>. I want to focus on making large language models more reliable and more efficient: models that know when to answer, when to hold back, and that don't need enormous compute to do it well."),
]
LIKES = [("map", "Going on outings"), ("compass", "Exploring new things"), ("film", "Watching movies"), ("book", "Reading books")]

# Fun facts grid (About section). Photos: (file, caption)
FUN_PHOTOS = {
    "never_give_up": ("never_give_up.jpg", "Never give up: a wall quote that keeps me going"),
    "persistence": ("persistence.jpg", "A wall quote I agree with: persistence matters"),
}
HEIGHT_CM = 165  # 5 ft 5 in

EDUCATION = [
    ("BSc in Computer Science & Engineering", "United International University · 2022–2026 · CGPA 3.83/4.00", "Thesis: How Much Does Decipherment Depend on the Reference Language? Evidence from Controlled Reference Removal"),
    ("Higher Secondary Certificate, Science", "Shaheed Bir Uttam Lt. Anwer Girls College · 2018–2020 · GPA 5.00", ""),
    ("Secondary School Certificate, Science", "Bhashantek High School and College · 2013–2017 · GPA 5.00", ""),
]
NUMBERS = [("1", "Peer-reviewed IEEE paper"), ("1", "arXiv preprint, first author"), ("3", "Manuscripts in progress"), ("6+", "Years teaching and mentoring")]
SERVICE = [
    ("2023–2024 · Teaching", "Grader, UIU Academic Support", "Supported students in SPL, OOP, DSA, ML, AI, Computer Architecture and DBMS."),
    ("6+ years · Teaching", "Private tutoring & mentoring", "Academic guidance and course-based support for students."),
    ("Leadership", "Assistant Head of IT, UIU Sports Club", "Member of UIU Computer Club and UIU English Language Forum (design)."),
]

# photos: (file in photos/, caption, wide?)  -- first photo sits at the back of the stack
ACHIEVEMENTS = [
    dict(g="sky", m="August 2026 · Recognition · CHI Lab, Islamabad, Pakistan", t="Early Career Researcher (ECR-1C), ICRI-STE", feat=True,
         d="I'm honoured to share a new milestone in my research journey: I've been officially recognised as an Early Career Researcher (ECR-1C) and granted complimentary membership in the ICRI-STE Future Leaders Network. I'm also grateful to join the Computational Healthcare Intelligence Lab (CHI Lab), ICRI-STE, as an Academic & Clinical Collaborator, with my research recognised as aligned with the lab's scope. I'm looking forward to contributing to interdisciplinary research in AI, ML and computational healthcare.",
         photos=[("ecr_letter.jpg", "ICRI-STE letter confirming ECR-1C membership and CHI Lab collaboration, 10 August 2026", True)]),
    dict(g="peach", m="Spring 2026 · Award", t="First Runner-Up, CSE Project Show",
         d="Our final year design project (thesis) won First Runner-Up at the CSE Project Show Spring 26, organised by the Department of CSE, United International University.",
         photos=[("cse_stage.jpg", "Award winners on stage at the CSE Project Show, Spring 26", True),
                 ("cse_award.jpg", "Receiving the First Runner-Up award at the CSE Project Show, Spring 26", False),
                 ("cse_trophy.jpg", "With the CSE Project Show trophy at UIU", False)]),
    dict(g="lilac", m="2025 · Publication", t="My first publication: IEEE BigData 2025",
         d="This one means a lot to me. StagRAG, my very first paper, a diagnostic framework for RAG failures in medical reasoning, was published at the IEEE International Conference on Big Data in Macau, China. Seeing my name in IEEE for the first time made me really proud.",
         photos=[("ieee_stagrag.jpg", "StagRAG paper page on IEEE Xplore, with Mahmuda Akter Sristy as an author", True)]),
    dict(g="lime", m="2025 · Award", t="Runner-Up, University Innovation Hub Program",
         d="Our team Codex won BDT 30,000 in pre-seed funding for HealthyEats 2.0 at the UIHP Launchpad, sponsored by the World Bank and Bangladesh's ICT Division.",
         photos=[("uihp_all.jpg", "All winning teams of the University Innovation Hub Program at UIU", True),
                 ("uihp_team.jpg", "Team Codex receiving the BDT 30,000 prize", True),
                 ("uihp_me.jpg", "With the BDT 30,000 cheque for team Codex", False)]),
]

# --------------------------------------------------------------------------
# RENDERING
# --------------------------------------------------------------------------

def prep_images():
    out = DIST / "img"
    out.mkdir(parents=True, exist_ok=True)
    shutil.copy(PHOTOS / "portrait.webp", out / "portrait.webp")
    for a in ACHIEVEMENTS:
        for f, _, _ in a["photos"]:
            im = ImageOps.exif_transpose(Image.open(PHOTOS / f)).convert("RGB")
            im.thumbnail((1200, 1200))
            im.save(out / (pathlib.Path(f).stem + ".webp"), "WEBP", quality=80, method=6)
    # real map tile (OpenStreetMap) for the hometown card
    Image.open(PHOTOS / "map_dhaka.png").convert("RGB").save(out / "map_dhaka.webp", "WEBP", quality=82, method=6)
    # About story polaroids and fun-fact photos
    for f, _ in FUN_PHOTOS.values():
        im = ImageOps.exif_transpose(Image.open(PHOTOS / f)).convert("RGB")
        im.thumbnail((900, 900))
        im.save(out / (pathlib.Path(f).stem + ".webp"), "WEBP", quality=80, method=6)


def webp(f):
    return "img/" + pathlib.Path(f).stem + ".webp"


def r_interests():
    return "".join(f'<div class="int" style="--g:{G[g]}"><i>{svg(k)}</i><b>{e(t)}</b><span>{e(d)}</span></div>' for g, k, t, d in INTERESTS)


def r_jobs():
    org = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 21V7l8-4 8 4v14"/><path d="M9 21v-5h6v5M8 10h.01M12 10h.01M16 10h.01"/></svg>'
    return "".join(
        f'<article class="job2"><div class="jtop"><span class="d">{e(d)}</span><span class="num">0{i + 1}</span></div>'
        f'<h3>{e(t)}</h3><div class="o">{org}<span>{e(o)}</span></div><ul class="ticks">'
        + "".join(f"<li>{e(x)}</li>" for x in pts) + "</ul></article>"
        for i, (d, t, o, pts) in enumerate(JOBS))


# Experience layout: "timeline" (scroll-lit, expandable) or "cards" (the earlier .job2 grid)
JOBS_STYLE = "timeline"
JOB_TAGS = [
    ["RAG", "DPO", "Refusal calibration", "Medical benchmark"],
    ["Oncology", "Pancreatic cancer", "GNN", "CT radiomics", "Clinical NLP"],
    ["Medical scribing", "Clinical knowledge base", "Bengali speech"],
    ["RAG", "Medical QA", "IEEE BigData"],
]


def r_timeline():
    org = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 21V7l8-4 8 4v14"/><path d="M9 21v-5h6v5M8 10h.01M12 10h.01M16 10h.01"/></svg>'
    items = []
    for i, (d, t, o, pts) in enumerate(JOBS):
        tags = "".join(f"<span>{e(x)}</span>" for x in (JOB_TAGS[i] if i < len(JOB_TAGS) else []))
        op = "true" if i == 0 else "false"
        items.append(
            f'<li class="ti{" open" if i == 0 else ""}"><span class="tdot" aria-hidden="true"></span><div class="tcard">'
            f'<button class="thead" aria-expanded="{op}"><span class="d">{e(d)}</span><span class="chev" aria-hidden="true"></span>'
            f'<h3>{e(t)}</h3><span class="o">{org}{e(o)}</span><span class="tags">{tags}</span></button>'
            f'<div class="tbody"><div><ul class="ticks">' + "".join(f"<li>{e(x)}</li>" for x in pts) + '</ul></div></div></div></li>')
    return '<ol class="tl" id="tl"><i class="tl-fill" aria-hidden="true"></i>' + "".join(items) + "</ol>"


def r_experience():
    return r_timeline() if JOBS_STYLE == "timeline" else f'<div class="jobs2">{r_jobs()}</div>'


def r_filters():
    return "".join(f'<button id="f-{k}" data-k="{k}" aria-pressed="{"true" if i == 0 else "false"}">{e(n)}</button>' for i, (k, n) in enumerate(AREAS))


def r_pubs():
    out = []
    for p in PUBS:
        link = f'<a class="plink" href="{e(p["link"][1])}">{e(p["link"][0])} ↗</a>' if p["link"] else ""
        out.append(
            f'<article class="pub" data-a="{p["a"]}"><div class="py">{e(p["y"] or "Ongoing")}</div>'
            f'<div class="pbody"><h3>{e(p["t"])}</h3><div class="au">{p["au"]}</div>'
            f'<div class="pmeta"><span class="pst">{e(p["s"])}</span>{("<em>" + e(p["v"]) + "</em>") if p["v"] != p["s"] else ""}{link}</div></div></article>')
    return "".join(out)


def r_projects():
    names = "".join(f"<span>{e(t)}</span><i>✦</i>" for _, t, _, _, _ in PROJECTS)
    band = f'<div class="pmarq" aria-hidden="true"><div class="pmt">{names}{names}{names}{names}</div></div>'
    rows = "".join(
        f'<li><a href="{e(u)}"><span class="pn">{e(t)}</span><span class="pd">{e(d)}</span>'
        f'<span class="pt">{e(st.replace(" · ", " / "))}</span><span class="pa" aria-hidden="true">↗</span></a></li>'
        for _, t, st, d, u in PROJECTS)
    return f'<ol class="plist3">{rows}</ol>'


def r_skills():
    return '<dl class="skl">' + "".join(f'<div><dt>{e(t)}</dt><dd>{e(d)}</dd></div>' for t, d in SKILLS) + "</dl>"


def r_story():
    paras = "".join(f"<h3>{e(h)}</h3><p>{p}</p>" for h, p in STORY)
    likes = "".join(f'<span class="like">{svg(k)}{e(t)}</span>' for k, t in LIKES)
    return (f'<div class="txt"><p style="font-size:clamp(19px,1.6vw,22px)">Hi there! I\'m <b>Sristy</b>, a Research Assistant at the Institute for Advanced Research, United International University, '
            f'working on NLP, large language models and retrieval-augmented generation.</p>{paras}'
            f'</div>'
            '<div class="stick">'
            '<figure class="pol" style="--r:4deg"><img src="img/cse_trophy.webp" alt="Sristy with the CSE Project Show trophy" loading="lazy"><figcaption>CSE Project Show, Spring 26</figcaption></figure>'
            '</div>')


FLOWER = ('<svg class="flower" viewBox="-50 -50 100 100" aria-hidden="true">'
          '<path class="stem" d="M0 10 C 4 30, -4 38, 0 50" />'
          '<path class="leaf" d="M1 34 C 14 24, 22 30, 24 26 C 16 36, 8 38, 1 34Z"/>'
          + "".join(f'<ellipse class="pet" rx="9" ry="17" cy="-16" transform="rotate({a})" style="--a:{a}deg"/>' for a in range(0, 360, 45))
          + '<circle class="mid" r="9"/></svg>')

STICK = ('<svg class="stick-fig" viewBox="0 0 60 120" aria-hidden="true"><circle cx="30" cy="16" r="11"/>'
         '<path d="M30 27v45M30 40 12 58M30 40l18 18M30 72 16 112M30 72l14 40"/></svg>')


def fphoto(k, cls=""):
    f, c = FUN_PHOTOS[k]
    return f'<figure class="fc ph {cls}"><img src="{webp(f)}" alt="{e(c)}" loading="lazy"><figcaption>{e(c)}</figcaption></figure>'


def r_fun():
    likes = "".join(f'<span class="like">{svg(k)}{e(t)}</span>' for k, t in LIKES)
    ft, inch = divmod(round(HEIGHT_CM / 2.54), 12)
    return f'''<h3 class="funh">A few fun facts</h3>
<div class="bento">
 <div class="fc loc"><span class="lbl">Hometown</span>
  <div class="map done" id="map"><img src="img/map_dhaka.webp" alt="Map of Dhaka-1206, Bangladesh"><span class="mpin" aria-hidden="true"><i></i></span><span class="mlabel">Dhaka</span>
   <span class="mlive"><i></i>Live · <b id="dhaka-time">…</b></span>
   <a class="mopen" href="https://www.google.com/maps?q=23.8223,90.4030&amp;z=14">Open map ↗</a>
   <small class="attr">Map data © Google</small></div>
  <p>I'm from <b>{e(HOME_TOWN)}</b>.</p></div>
 <div class="fc hgt"><span class="lbl">Height</span>{STICK}<p>I'm <button id="hbtn" class="unit" data-cm="{HEIGHT_CM}" data-ft="{ft} ft {inch} in">{ft} ft {inch} in</button> tall.</p><p class="mut">Tap the number to switch units.</p></div>
 {fphoto("never_give_up", "tall")}
 <div class="fc grd" id="garden"><span class="lbl">Favourite hobby</span>{FLOWER}<p>I love <b>gardening</b>, and flowers are my favourite thing to grow.</p><p class="mut">Tap the flower to change its colour.</p></div>
 {fphoto("persistence", "tall")}
 <div class="fc hob"><span class="lbl">Off the clock</span><p>Away from research, you'll find me:</p><div class="likes">{likes}</div></div>
 <div class="fc fb"><span class="lbl">Social</span><p>Say hi on social media too.</p><div class="soc3"><a href="{FACEBOOK}">Facebook ↗</a><a href="{LINKEDIN}">LinkedIn ↗</a><a href="{GITHUB}">GitHub ↗</a></div></div>
</div>'''


def r_facts():
    edu = "".join(f'<div><span><b>{e(t)}</b>{e(s)}{("<br>" + e(x)) if x else ""}</span></div>' for t, s, x in EDUCATION)
    nums = "".join(f"<div><b>{e(n)}</b><span>{e(t)}</span></div>" for n, t in NUMBERS)
    return (f'<div class="facts"><div class="panel"><h3 style="font-size:20px">Education</h3><div class="edu">{edu}</div></div>'
            f'<div class="nums" style="--g:linear-gradient(135deg,var(--violet),var(--peach))">{nums}</div></div>')


def r_service():
    return "".join(f'<div class="hn"><small>{e(m)}</small><h3>{e(t)}</h3><p>{e(d)}</p></div>' for m, t, d in SERVICE)


def r_achievements():
    out = []
    for a in ACHIEVEMENTS:
        if a["photos"]:
            wcls = ' class="w"'
            imgs = "".join(f'<img src="{webp(f)}" alt="{e(c)}"{wcls if wide else ""} loading="lazy">' for f, c, wide in a["photos"])
            media = f'<button class="stack3" aria-label="View photos: {e(a["t"])}">{imgs}</button>'
            n = f'<span class="n">{len(a["photos"])} photo{"s" if len(a["photos"]) > 1 else ""} · tap to view</span>'
        else:
            media = f'<div class="ph">{svg("paper")}</div>'
            n = ""
        out.append(f'<article class="ac{" feat" if a.get("feat") else ""}" style="--g:{G[a["g"]]}">{media}<div class="bd"><small>{e(a["m"])}</small><h3>{e(a["t"])}</h3><p>{e(a["d"])}</p>{n}</div></article>')
    return "".join(out)


SECTIONS = [("home", "Home"), ("interests", "Interests"), ("research", "Research"), ("publications", "Publications"),
            ("projects", "Projects"), ("about", "About"), ("achievements", "Achievements"), ("contact", "Contact")]
TILES = {"home": "linear-gradient(135deg,var(--lilac),var(--peach))", "interests": "linear-gradient(135deg,var(--lilac),#ebc5fc)",
         "research": "linear-gradient(135deg,var(--peach),#ffc8a8)", "publications": "linear-gradient(135deg,var(--lime),var(--mint))",
         "projects": "linear-gradient(135deg,var(--sky),#d9f7fb)", "about": "linear-gradient(135deg,var(--peri),var(--lilac))",
         "achievements": "linear-gradient(135deg,#ffd36e,var(--peach))", "contact": "linear-gradient(135deg,#c3d7fd,#ebc5fc)"}


def page():
    css = (SRC / "style.css").read_text()
    js = (SRC / "app.js").read_text()
    bg3d = (SRC / "bg3d.js").read_text()
    topnav = "".join(f'<a href="#{k}">{n}</a>' for k, n in SECTIONS[1:] if k != "contact")
    menu = "".join(f'<a href="#{k}" style="--t:{TILES[k]}"><i></i>{n}</a>' for k, n in SECTIONS)
    soc = f'<a href="{e(SCHOLAR)}">SCHOLAR</a><a href="{ORCID}">ORCID</a><a href="{GITHUB}">GITHUB</a><a href="{LINKEDIN}">LINKEDIN</a><a href="{FACEBOOK}">FACEBOOK</a><a href="mailto:{EMAIL}">EMAIL</a>'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{NAME}</title>
<meta name="claude:search" content="A personal academic research portfolio for an AI and machine learning researcher working on NLP, large language models, retrieval-augmented generation and medical AI. Visitors move through full-screen pastel sections for research interests, experience, publications, projects, a personal about story, achievements with photo galleries, and contact. White studio-style site with soft gradient orbs, a cut-out portrait, bouncy hover effects and a dark mode toggle.">
<meta name="description" content="{NAME}: Research Assistant working on NLP, LLMs and retrieval-augmented generation for medicine and low-resource languages.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<script>try{{if(localStorage.getItem('ms-theme')==='dark')document.documentElement.classList.add('dark')}}catch(e){{}}</script>
<style>
{css}</style>
</head>
<body>
<canvas id="bg3d" aria-hidden="true"></canvas>

<div id="ld" aria-hidden="true">
 <svg viewBox="0 0 80 80" fill="none" stroke="#292929" stroke-width="1.3"><path d="M40 8c10 0 14 10 8 18s-20 6-22-4 4-14 14-14Z"/><path d="M68 34c4 10-4 18-13 16s-12-14-4-20 13-6 17 4Z"/><path d="M50 70c-9 6-19 0-18-10s13-14 20-7 7 12-2 17Z"/><path d="M14 54c-8-6-6-18 4-20s17 8 12 16-8 10-16 4Z"/></svg>
 <p>Training the model…</p>
 <b id="cnt">0</b>
</div>

<header>
 <a class="wm brand" href="#home"><span class="mark" aria-hidden="true"><i></i><i></i><i></i><i></i></span>sristy<em>.</em></a>
 <nav class="top" id="topnav" aria-label="Main">{topnav}</nav>
 <a class="talk" href="#contact">Let's talk</a>
 <button id="mode" aria-label="Switch between light and dark mode"></button>
 <button id="burg" aria-label="Open menu" aria-expanded="false"><i></i><i></i></button>
</header>

<div id="menu"><div class="art"></div><nav id="mnav">{menu}<div class="soc">{soc}</div></nav></div>
<div id="pill"><i id="pt"></i><span id="pn">Home</span><a href="#home" aria-label="Back to top">▲</a></div>

<main>
<section class="world" id="home" data-n="Home">
 <div class="blobs" aria-hidden="true"><i></i><i></i><i></i></div>
 <div class="stage">
  <div class="lead">
   <p class="hi"><span class="hand" aria-hidden="true"><i></i><i></i><i></i><i></i></span>Hi there! I'm Sristy.</p>
   <h1>Making language models you can trust.</h1>
   <div class="now"><span class="dot"></span><span>Currently building <b>SAP-DPO</b>, refusal calibration for RAG models, at IAR, UIU</span></div>
   <div class="stickers"><span style="--c:var(--lilac)">IEEE BigData 2025</span><span style="--c:var(--sky)">Dhaka, Bangladesh</span><span style="--c:var(--peach)">NLP · LLMs · RAG</span></div>
  </div>
  <div class="orbwrap">
   <div class="orb"></div>
   <i class="bit a"></i><i class="bit b"></i><i class="bit c"></i>
   <img class="me" src="img/portrait.webp" alt="{NAME}">
  </div>
  <div class="side">
   <p>Hi, I'm <b>{NAME}</b>, a Research Assistant at the Institute for Advanced Research, United International University. I work on <b>NLP, LLMs and retrieval-augmented generation</b> for medicine and low-resource languages.</p>
   <a class="cta" href="#publications"><span><small>Discover</small><br><b>Research</b></span><em>Enter</em></a>
   <div class="soc2">{soc}</div>
  </div>
 </div>
</section>

<section class="world tint" id="interests" data-n="Interests"><div class="inner">
 <div class="kick"><i></i>Research interests</div>
 <h2>What I'm curious about</h2>
 <p class="sub">The questions that drive my research, from how language models reason to how AI can work safely in medicine.</p>
 <div class="ints">{r_interests()}</div>
</div></section>

<section class="world tint" id="research" data-n="Research"><div class="inner">
 <div class="kick"><i></i>Research experience</div>
 <h2>Where I do the work</h2>
 <p class="sub">From refusal calibration in RAG models to Bengali clinical speech resources.</p>
 {r_experience()}
</div></section>

<section class="world tint" id="publications" data-n="Publications"><div class="inner">
 <div class="kick"><i></i>Publications &amp; research projects</div>
 <h2>Papers</h2>
 <p class="profiles"><a href="{e(SCHOLAR)}">Google Scholar <i>↗</i></a><a href="{ORCID}">ORCID · 0009-0004-1132-506X <i>↗</i></a></p>
 <div class="fil" id="fil" role="group" aria-label="Filter by research area">{r_filters()}</div>
 <div class="plist" id="track">{r_pubs()}</div>
</div></section>

<section class="world tint" id="projects" data-n="Projects"><div class="inner">
 <div class="kick"><i></i>Projects &amp; skills</div>
 <h2>Things I've built</h2>
 <div class="proj3">{r_projects()}</div>
 <h3 class="skh">Skills</h3>
 {r_skills()}
</div></section>

<section class="world tint" id="about" data-n="About"><div class="inner">
 <div class="kick"><i></i>About me</div>
 <h2>A little more about me</h2>
 <div class="story">{r_story()}</div>
 {r_fun()}
 {r_facts()}
 <div class="hon" style="grid-template-columns:repeat(auto-fit,minmax(min(260px,100%),1fr))">{r_service()}</div>
</div></section>

<section class="world tint" id="achievements" data-n="Achievements"><div class="inner">
 <div class="kick"><i></i>Achievements</div>
 <h2>Moments I'm proud of</h2>
 <p class="sub">Hover a card to fan out its photos, or tap to see them full size.</p>
 <div class="ach">{r_achievements()}</div>
</div></section>

<section class="world" id="contact" data-n="Contact"><div class="inner">
 <h2>Say hello.</h2>
 <p class="sub">Open to research collaborations, graduate study and research roles in NLP, LLM reliability and medical AI. Based in Dhaka, Bangladesh. References available on request.</p>
 <div class="cl">
  <a href="mailto:{EMAIL}"><b>Email <i>↗</i></b><span>{EMAIL}</span></a>
  <a href="{GITHUB}"><b>GitHub <i>↗</i></b><span>github.com/MSristy</span></a>
  <a href="{e(SCHOLAR)}"><b>Google Scholar <i>↗</i></b><span>Publications &amp; citations</span></a>
  <a href="{ORCID}"><b>ORCID <i>↗</i></b><span>0009-0004-1132-506X</span></a>
  <a href="{LINKEDIN}"><b>LinkedIn <i>↗</i></b><span>in/mahmuda-sristy</span></a>
  <a href="{FACEBOOK}"><b>Facebook <i>↗</i></b><span>mahmudaakter.sristy</span></a>
 </div>
</div></section>
</main>
<footer class="cloud">
 <svg class="wave" viewBox="0 0 1440 220" preserveAspectRatio="none" aria-hidden="true"><path d="M0 120 C 120 60 260 70 340 110 C 420 60 520 40 600 90 C 660 20 800 10 860 80 C 940 40 1040 50 1090 110 C 1160 60 1300 50 1360 100 C 1400 80 1425 85 1440 90 V220 H0Z"/><path class="w2" d="M0 170 C 160 120 300 130 380 165 C 470 125 600 120 680 160 C 780 115 900 120 980 160 C 1080 120 1220 125 1300 160 C 1360 140 1410 140 1440 150 V220 H0Z"/></svg>
 <div class="fin">
  <div class="fb1"><a class="wm" href="#home">sristy</a><p>Making language models you can trust.</p><p class="mut">{e(HOME_TOWN)}</p></div>
  <div><h4>Explore</h4>{topnav}</div>
  <div><h4>Connect</h4><a href="mailto:{EMAIL}">Email</a><a href="{e(SCHOLAR)}">Google Scholar</a><a href="{ORCID}">ORCID</a><a href="{GITHUB}">GitHub</a><a href="{LINKEDIN}">LinkedIn</a><a href="{FACEBOOK}">Facebook</a></div>
 </div>
 <div class="copy"><span>© 2026 {NAME}. All rights reserved.</span><a href="#home">Back to top ↑</a></div>
</footer>

<div id="lb" role="dialog" aria-modal="true" aria-label="Photo viewer"><img id="lbi" alt=""><p id="lbc"></p><div class="row"><button id="lbp" aria-label="Previous photo">←</button><button id="lbx" aria-label="Close">✕</button><button id="lbn" aria-label="Next photo">→</button></div></div>

<script>
{js}</script>
<script>
{bg3d}</script>
</body>
</html>
'''


def build():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    prep_images()
    (DIST / "index.html").write_text(page(), encoding="utf-8")
    print(f"Built {DIST / 'index.html'}")


if __name__ == "__main__":
    build()
    if "--serve" in sys.argv:
        handler = lambda *a, **k: http.server.SimpleHTTPRequestHandler(*a, directory=str(DIST), **k)
        with socketserver.TCPServer(("", 8000), handler) as srv:
            print("Serving at http://localhost:8000")
            srv.serve_forever()
