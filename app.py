import streamlit as st
from groq import Groq
from dotenv import load_dotenv
from fpdf import FPDF
from io import BytesIO
import random
import time
import os        

# ---------------- LOAD ENV ---------------- #

load_dotenv()

# ---------------- GROQ CLIENT ---------------- #

client = Groq(
    api_key=st.secrets("GROQ_API_KEY")
)

# ---------------- PDF FUNCTION ---------------- #

def create_pdf(content):

    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Arial", size=12)

    content = content.encode('latin-1', 'replace').decode('latin-1')

    lines = content.split("\n")

    for line in lines:
        pdf.multi_cell(0, 10, line)

    pdf_output = pdf.output(dest='S').encode('latin-1')

    return BytesIO(pdf_output)

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="AI Patent Idea Generator",
    page_icon="💡",
    layout="wide"
)

# ---------------- PREMIUM CSS ---------------- #

st.markdown("""
<style>
/* HONEYCOMB BACKGROUND */

.honeycomb-bg {
    position: fixed;
    inset: 0;
    z-index: -2;
    overflow: hidden;

    background:
        radial-gradient(
            circle at center,
            rgba(0,255,140,0.16) 0%,
            #03060a 65%
        );
}

/* HEXAGON GRID */

.honeycomb-bg::before {

    content: "";

    position: absolute;

    inset: 0;

    background-image:

        repeating-linear-gradient(
            90deg,

            transparent 0px,
            transparent 80px,

            rgba(255,0,70,0.0) 81px,
            rgba(255,0,70,0.95) 84px,
            rgba(255,0,70,0.0) 87px,

            transparent 150px
        ),

        repeating-linear-gradient(
            90deg,

            transparent 0px,
            transparent 120px,

            rgba(0,255,120,0.0) 121px,
            rgba(0,255,120,0.85) 124px,
            rgba(0,255,120,0.0) 127px,

            transparent 220px
        );

    background-size:
        220px 100%,
        320px 100%;

    opacity: 0.28;

    animation:
        redShower 6s linear infinite,
        greenShower 10s linear infinite;
}

/* GREEN GLOW OVERLAY */

.honeycomb-bg::after {

    content: "";

    position: absolute;

    inset: 0;

    background:
        radial-gradient(
            circle at 50% 50%,
            rgba(0,255,140,0.14),
            transparent 65%
        );

    animation: pulseGlow 6s ease-in-out infinite;
}

/* Animation */
@keyframes redShower {

    from {

        background-position:
            0 0,
            0 0;
    }

    to {

        background-position:
            0 -800px,
            0 0;
    }
}

@keyframes greenShower {

    from {

        background-position:
            0 0,
            0 0;
    }

    to {

        background-position:
            0 0,
            0 800px;
    }
}

@keyframes honeyMove {
    from {
        transform: translateY(0px);
    }
    to {
        transform: translateY(-140px);
    }
}

@keyframes pulseGlow {
    0% {
        opacity: 0.4;
    }
    50% {
        opacity: 0.9;
    }
    100% {
        opacity: 0.4;
    }
}

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@600;700;800;900&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Audiowide&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Syncopate:wght@700&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;800;900&family=Rajdhani:wght@400;500;600;700&display=swap');
            
html, body, [class*="css"] {
    font-family:'Syncopate', sans-serif;
}

/* MAIN BACKGROUND */

.stApp {
    position: relative;
    z-index: 1;
            
    min-height: 100vh;

    background:
        linear-gradient(
            135deg,
            #000000 0%,
            #050505 30%,
            #1a0008 60%,
            #380811 100%
        );

    color: white;

    overflow-x: hidden;

    position: relative;
}

/* FLOATING TECH BACKGROUND */

.tech-background {

    position: absolute;

    width: 100%;
    height: 100%;

    top: 0;
    left: 0;

    z-index: 0;

    overflow: hidden;

    pointer-events: none;
}

.tech-icon {

    position: absolute;

    color: rgba(255,255,255,0.03);

    font-size: 40px;

    animation-timing-function: linear;
    animation-iteration-count: infinite;
}

.icon1 { left:5%; animation: float1 18s infinite; }
.icon2 { left:18%; animation: float2 25s infinite; }
.icon3 { left:30%; animation: float3 22s infinite; }
.icon4 { left:45%; animation: float4 20s infinite; }
.icon5 { left:60%; animation: float5 24s infinite; }
.icon6 { left:78%; animation: float6 18s infinite; }
.icon7 { left:88%; animation: float7 26s infinite; }

@keyframes float1 {
    from { top:100%; transform:rotate(0deg); }
    to { top:-10%; transform:rotate(360deg); }
}

@keyframes float2 {
    from { top:110%; transform:translateX(0px); }
    to { top:-15%; transform:translateX(60px); }
}

@keyframes float3 {
    from { top:120%; transform:rotate(0deg); }
    to { top:-10%; transform:rotate(-360deg); }
}

@keyframes float4 {
    from { top:100%; transform:translateY(0px); }
    to { top:-15%; transform:translateY(-50px); }
}

@keyframes float5 {
    from { top:120%; transform:rotate(0deg); }
    to { top:-20%; transform:rotate(180deg); }
}

@keyframes float6 {
    from { top:110%; transform:translateX(0px); }
    to { top:-10%; transform:translateX(-60px); }
}

@keyframes float7 {
    from { top:100%; transform:rotate(0deg); }
    to { top:-20%; transform:rotate(360deg); }
}

/* SIDEBAR */

section[data-testid="stSidebar"] {

    background: rgba(15,15,15,0.75);

    backdrop-filter: blur(18px);

    border-right: 1px solid rgba(255,0,60,0.15);
}

/* GLASS CARDS */

.feature-card {

    background: rgba(255,255,255,0.04);

    border-radius: 26px;

    padding: 28px;

    border: 1px solid rgba(255,0,60,0.10);

    backdrop-filter: blur(16px);

    transition: all 0.35s ease;

    position: relative;

    overflow: hidden;
}

/* FEATURE CARD HOVER BLUE EFFECT */

.feature-card {
    transition: all 0.4s ease;
    cursor: pointer;
}

.feature-card:hover {

    transform: translateY(-8px);

    border: 1px solid rgba(0,170,255,0.7);

    background:
        linear-gradient(
            135deg,
            rgba(0,120,255,0.20),
            rgba(0,20,40,0.75)
        );

    box-shadow:
        0 0 25px rgba(0,140,255,0.45),
        0 0 60px rgba(0,140,255,0.18);

}

/* Glow text on hover */

.feature-card:hover h2 {
    color: #7dd3fc;
    text-shadow: 0 0 12px rgba(0,170,255,0.8);
}

/* Emoji glow */

.feature-card:hover div:first-child {
    filter: drop-shadow(0 0 10px rgba(0,170,255,0.9));
}

.feature-card::before {

    content: "";

    position: absolute;

    width: 200%;
    height: 200%;

    background:
        linear-gradient(
            45deg,
            transparent,
            rgba(255,0,60,0.08),
            transparent
        );

    top: -50%;
    left: -50%;

    transform: rotate(25deg);

    animation: shine 6s linear infinite;
}

@keyframes shine {

    0% {
        transform: translateX(-100%) rotate(25deg);
    }

    100% {
        transform: translateX(100%) rotate(25deg);
    }
}

.feature-card:hover {

    transform: translateY(-12px) scale(1.02);

    box-shadow:
        0 20px 40px rgba(255,0,60,0.18);

    border: 1px solid rgba(255,0,60,0.25);
}

/* 3D CHAT BOXES */

[data-testid="stChatMessage"] {

    background:
        linear-gradient(
            145deg,
            rgba(255,255,255,0.08),
            rgba(255,255,255,0.03)
        );

    border-radius: 28px;

    padding: 22px;

    margin-bottom: 18px;

    border:
        1px solid rgba(255,0,60,0.12);

    backdrop-filter: blur(20px);

    position: relative;

    overflow: hidden;

    transform-style: preserve-3d;

    transition:
        transform 0.35s ease,
        box-shadow 0.35s ease,
        border 0.35s ease;

    animation: chatEntry 0.5s ease;
}

/* GLOW BORDER */

[data-testid="stChatMessage"]::before {

    content: "";

    position: absolute;

    inset: 0;

    padding: 1px;

    border-radius: 28px;

    background:
        linear-gradient(
            135deg,
            rgba(255,0,60,0.4),
            transparent,
            rgba(255,0,60,0.3)
        );

    -webkit-mask:
        linear-gradient(#fff 0 0) content-box,
        linear-gradient(#fff 0 0);

    -webkit-mask-composite: xor;

    mask-composite: exclude;

    pointer-events: none;
}

/* SHINE EFFECT */

[data-testid="stChatMessage"]::after {

    content: "";

    position: absolute;

    width: 200%;
    height: 200%;

    top: -50%;
    left: -50%;

    background:
        linear-gradient(
            45deg,
            transparent,
            rgba(255,255,255,0.08),
            transparent
        );

    transform: rotate(25deg);

    animation: shineMove 6s linear infinite;
}

/* HOVER 3D EFFECT */

[data-testid="stChatMessage"]:hover {

    transform:
        perspective(1200px)
        rotateX(4deg)
        rotateY(-4deg)
        translateY(-6px)
        scale(1.01);

    box-shadow:
        0 18px 40px rgba(255,0,60,0.22);

    border:
        1px solid rgba(255,0,60,0.25);
}

/* ENTRY ANIMATION */

@keyframes chatEntry {

    from {

        opacity: 0;

        transform:
            translateY(20px)
            scale(0.96);
    }

    to {

        opacity: 1;

        transform:
            translateY(0px)
            scale(1);
    }
}

/* SHINE ANIMATION */

@keyframes shineMove {

    0% {
        transform:
            translateX(-100%)
            rotate(25deg);
    }

    100% {
        transform:
            translateX(100%)
            rotate(25deg);
    }
}

/* BUTTONS */

.stButton button {

    background:
        linear-gradient(to right, #ff003c, #7a001d);

    color: white;

    border: none;

    border-radius: 16px;

    padding: 14px 26px;

    font-size: 18px;

    font-weight: 600;

    transition: all 0.3s ease;
}

.stButton button:hover {

    transform: scale(1.06);

    box-shadow:
        0 12px 28px rgba(255,0,60,0.35);
}

/* ========================= */
/* PREMIUM FUTURISTIC CHATBAR */
/* ========================= */

.stChatInputContainer {

    background: transparent !important;

    border: none !important;

    box-shadow: none !important;

    padding-bottom: 20px;
}

/* Main wrapper */

.stChatInputContainer > div {

    background:
        linear-gradient(
            135deg,
            rgba(8,10,25,0.98),
            rgba(35,0,20,0.96)
        ) !important;

    border:
        1px solid rgba(255,0,90,0.35) !important;

    border-radius: 26px !important;

    padding: 14px 18px !important;

    backdrop-filter: blur(18px);

    transition: all 0.35s ease;

    box-shadow:
        0 0 20px rgba(255,0,80,0.18),
        inset 0 0 12px rgba(255,255,255,0.03);
}

/* Hover */

.stChatInputContainer > div:hover {

    border:
        1px solid rgba(0,170,255,0.75) !important;

    box-shadow:
        0 0 30px rgba(0,170,255,0.35),
        0 0 60px rgba(0,170,255,0.12);
}

/* Text area */

.stChatInputContainer textarea {

    background: transparent !important;

    color: white !important;

    font-size: 17px !important;

    border: none !important;

    box-shadow: none !important;
}

/* Placeholder */

.stChatInputContainer textarea::placeholder {

    color: #94a3b8 !important;

    font-size: 15px !important;
}

/* Send button */

.stChatInputContainer button {

    background:
        linear-gradient(
            135deg,
            #ff0055,
            #7c00ff
        ) !important;

    border: none !important;

    border-radius: 14px !important;

    transition: all 0.3s ease !important;

    box-shadow:
        0 0 18px rgba(255,0,100,0.35);
}

/* Button hover */

.stChatInputContainer button:hover {

    transform: scale(1.08);

    box-shadow:
        0 0 25px rgba(0,170,255,0.5);
}
  
/* TITLES */

h1 {

    letter-spacing: 1px;
}

/* GLOW EFFECT */

.glow-text {

    color: white;

    text-shadow:
        0 0 10px rgba(255,0,60,0.7),
        0 0 25px rgba(255,0,60,0.4);
}
/* CHAT TEXT SIZE FIX */

[data-testid="stChatMessage"] h1 {
    font-size: 38px !important;
}

[data-testid="stChatMessage"] h2 {
    font-size: 30px !important;
}

[data-testid="stChatMessage"] h3 {
    font-size: 24px !important;
}

/* CHATGPT STYLE CHAT TEXT */

[data-testid="stChatMessage"] {

    font-size: 15px !important;

    line-height: 1.7 !important;
}

/* HEADINGS */

[data-testid="stChatMessage"] h1 {
    font-size: 28px !important;
    margin-bottom: 12px !important;
}

[data-testid="stChatMessage"] h2 {
    font-size: 24px !important;
    margin-bottom: 10px !important;
}

[data-testid="stChatMessage"] h3 {
    font-size: 20px !important;
    margin-bottom: 8px !important;
}

/* NORMAL TEXT */

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li {

    font-size: 15px !important;

    line-height: 1.8 !important;

    color: #f3f4f6;

    font-weight: 400 !important;
}

/* BULLETS */

[data-testid="stChatMessage"] ul {

    padding-left: 22px !important;
}

/* CODE BLOCKS */

[data-testid="stChatMessage"] code {

    background: rgba(255,255,255,0.08);

    padding: 3px 7px;

    border-radius: 8px;
}
/* FOOTER */

.footer {

    text-align: center;

    padding: 40px;

    color: #9ca3af;

    font-size: 14px;
}
            
/* ===== SIDEBAR LOGO ===== */

.sidebar-logo{
    display:flex;
    align-items:center;
    gap:14px;
    padding:20px 10px 25px 10px;
    margin-bottom:20px;
}

.logo-circle{
    width:65px;
    height:65px;
    border-radius:18px;
    background:linear-gradient(135deg,#ff004c,#7a001f);
    display:flex;
    align-items:center;
    justify-content:center;
    font-size:32px;
    box-shadow:0 0 25px rgba(255,0,90,0.5);
    animation: glow 3s infinite alternate;
}

.logo-text h1{
    color:white;
    font-size:30px;
    margin:0;
    font-weight:800;
    letter-spacing:1px;
}

.logo-text p{
    color:#cbd5e1;
    margin:0;
    font-size:13px;
    opacity:0.8;
}

/* glow animation */

@keyframes glow{
    from{
        box-shadow:0 0 10px rgba(255,0,90,0.4);
    }
    to{
        box-shadow:0 0 30px rgba(255,0,90,0.9);
    }
}
/* ===== MEGAN AI LOGO ===== */

.sidebar-logo{

    display:flex;

    align-items:center;

    gap:16px;

    padding:18px 10px 28px 10px;

    margin-bottom:18px;
}

/* LOGO CORE */

.logo-box{

    width:72px;

    height:72px;

    border-radius:22px;

    position:relative;

    display:flex;

    align-items:center;

    justify-content:center;

    background:
        linear-gradient(
            135deg,
            rgba(255,0,80,0.95),
            rgba(90,0,20,0.95)
        );

    box-shadow:
        0 0 20px rgba(255,0,80,0.45),
        0 0 50px rgba(255,0,80,0.18);

    overflow:hidden;

    animation: logoPulse 3s infinite alternate;
}

/* HEXAGON */

.logo-box::before{

    content:"";

    position:absolute;

    width:46px;

    height:46px;

    background:
        rgba(255,255,255,0.08);

    clip-path: polygon(
        25% 6%,
        75% 6%,
        100% 50%,
        75% 94%,
        25% 94%,
        0% 50%
    );

    border:
        1px solid rgba(255,255,255,0.18);
}
/* ===== ADVANCED SIDEBAR LOGO ===== */

.sidebar-logo{

    display:flex;

    align-items:center;

    gap:18px;

    padding:22px 10px 30px 10px;

    margin-bottom:25px;

    position:relative;
}

/* LOGO BOX */

.logo-box{

    width:78px;

    height:78px;

    border-radius:22px;

    background:linear-gradient(145deg,#1f1f1f,#0b0b0b);

    display:flex;

    align-items:center;

    justify-content:center;

    position:relative;

    overflow:hidden;

    border:1px solid rgba(255,255,255,0.08);

    box-shadow:
        0 0 20px rgba(0,0,0,0.8),
        inset 0 0 25px rgba(255,255,255,0.03);

    animation:logoFloat 4s ease-in-out infinite;
}


/* SHINING RED M */

.logo-ai{

    font-size:42px;

    font-weight:900;

    color:#ff1744;

    font-family:'Algerian', sans-serif;

    text-shadow:
        0 0 5px #ff1744,
        0 0 10px #ff1744,
        0 0 20px #ff1744,
        0 0 40px rgba(255,23,68,0.8);

    animation:redPulse 2s infinite alternate;
}


/* GLOW ANIMATION */

@keyframes redPulse{

    0%{

        transform:scale(1);

        text-shadow:
            0 0 5px #ff1744,
            0 0 10px #ff1744,
            0 0 20px #ff1744;
    }

    100%{

        transform:scale(1.08);

        text-shadow:
            0 0 10px #ff1744,
            0 0 20px #ff1744,
            0 0 40px #ff1744,
            0 0 70px rgba(255,23,68,0.9);
    }
}


/* FLOATING EFFECT */

@keyframes logoFloat{

    0%{

        transform:translateY(0px);
    }

    50%{

        transform:translateY(-4px);
    }

    100%{

        transform:translateY(0px);
    }
}

/* OUTER RING */

.logo-ring{

    position:absolute;

    width:110%;

    height:110%;

    border-radius:28px;

    border:1px solid rgba(0,170,255,0.45);

    animation: rotateRing 8s linear infinite;
}

/* TEXT */

.logo-text h1{

    margin:0;

    color:white;

    font-size:34px;

    font-weight:800;

    line-height:1;
}

.logo-text p{

    margin-top:6px;

    color:#94a3b8;

    font-size:13px;
}

/* BADGES */

.logo-badges{

    margin-top:12px;

    display:flex;

    gap:8px;

    flex-wrap:wrap;
}

.logo-badges span{

    padding:4px 10px;

    border-radius:999px;

    background:
        rgba(255,255,255,0.06);

    border:
        1px solid rgba(255,255,255,0.08);

    color:#7dd3fc;

    font-size:11px;

    letter-spacing:0.5px;
}

/* FLOAT */

@keyframes logoFloat{

    0%{
        transform:translateY(0px);
    }

    50%{
        transform:translateY(-5px);
    }

    100%{
        transform:translateY(0px);
    }
}

/* ROTATION */

@keyframes rotateRing{

    from{
        transform:rotate(0deg);
    }

    to{
        transform:rotate(360deg);
    }
}

/* AI LETTER */

.logo-ai{

    position:relative;

    z-index:2;

    font-size:34px;

    font-weight:900;

    font-family:Algerian, sans-serif;

    color:white;

    letter-spacing:2px;

    text-shadow:
        0 0 8px rgba(255,255,255,0.7),
        0 0 20px rgba(0,170,255,0.8),
        0 0 35px rgba(255,0,80,0.5);
}
/* TEXT */

.logo-text h1{

    margin:0;

    color:white;

    font-size:30px;

    font-weight:800;

    letter-spacing:1px;
}

.logo-text p{

    margin:0;

    color:#94a3b8;

    font-size:13px;

    letter-spacing:0.5px;
}

/* ANIMATION */

@keyframes logoPulse{

    from{

        transform:scale(1);

        box-shadow:
            0 0 15px rgba(255,0,80,0.35),
            0 0 35px rgba(255,0,80,0.15);
    }

    to{

        transform:scale(1.05);

        box-shadow:
            0 0 25px rgba(0,170,255,0.45),
            0 0 60px rgba(0,170,255,0.18);
    }
}


/* GREEN GLOW AI */

.green-ai{

    color:#39ff88;

    text-shadow:
        0 0 5px #39ff88,
        0 0 12px #39ff88,
        0 0 25px #00ff88,
        0 0 50px rgba(0,255,136,0.8);

    animation: greenGlow 2s infinite alternate;
}

@keyframes greenGlow{

    from{

        text-shadow:
            0 0 5px #39ff88,
            0 0 12px #39ff88,
            0 0 25px #00ff88;
    }

    to{

        text-shadow:
            0 0 10px #7dffb3,
            0 0 25px #39ff88,
            0 0 45px #00ff88,
            0 0 60px rgba(0,255,136,1);
    }
}
            
.main-title{

    font-size:72px;

    font-weight:500;

    text-align:center;

    color:white;

    text-shadow:
        0 0 20px rgba(255,0,80,0.6);
}

/* ================= HERO SECTION ================= */

.hero-container{

    text-align:center;

    padding-top:40px;

    padding-bottom:45px;

    position:relative;
}

/* BADGE */

.hero-badge{

    display:inline-block;

    padding:10px 22px;

    border-radius:999px;

    margin-bottom:25px;

    font-size:13px;

    letter-spacing:2px;

    font-weight:700;

    font-family:'Rajdhani', sans-serif;

    color:#7dffb3;

    background:
        rgba(0,255,136,0.08);

    border:
        1px solid rgba(0,255,136,0.18);

    box-shadow:
        0 0 20px rgba(0,255,136,0.12);
}

/* TITLE */

.main-hero-title{

    font-size:72px;

    font-weight:900;

    line-height:1;

    margin-bottom:20px;

    font-family:'Orbitron', sans-serif;

    color:white;

    letter-spacing:3px;

    text-shadow:
        0 0 12px rgba(255,255,255,0.5),
        0 0 35px rgba(255,0,90,0.35);
}

/* GREEN AI */

.green-ai{

    color:#39ff88;

    text-shadow:
        0 0 5px #39ff88,
        0 0 15px #39ff88,
        0 0 35px #00ff88,
        0 0 60px rgba(0,255,136,0.8);

    animation:greenPulse 2s infinite alternate;
}

/* SUBTITLE */

.hero-subtitle{

    max-width:780px;

    margin:auto;

    font-size:24px;

    line-height:1.9;

    font-family:'Rajdhani', sans-serif;

    font-weight:500;

    color:#cbd5e1;

    letter-spacing:0.5px;
}

/* GLOW ANIMATION */

@keyframes greenPulse{

    from{

        text-shadow:
            0 0 5px #39ff88,
            0 0 15px #39ff88,
            0 0 35px #00ff88;
    }

    to{

        text-shadow:
            0 0 10px #7dffb3,
            0 0 25px #39ff88,
            0 0 45px #00ff88,
            0 0 80px rgba(0,255,136,1);
    }
}    
/* FIX HERO CENTER ALIGNMENT */

.hero-container{

    width:100%;

    display:flex;

    flex-direction:column;

    align-items:center;

    justify-content:center;

    text-align:center;

    margin:auto;
}

/* FIX TITLE ALIGN */

.main-hero-title{

    text-align:center;

    width:100%;
}

/* FIX SUBTITLE */

.hero-subtitle{

    text-align:center;

    margin-top:10px;
}

/* FIX BADGE */

.hero-badge{

    margin-left:auto;

    margin-right:auto;
}
            
@keyframes heroGlow {

    0%{

        text-shadow:
            0 0 5px rgba(255,0,80,0.5),
            0 0 15px rgba(255,0,80,0.4),
            0 0 25px rgba(0,170,255,0.3);
    }

    100%{

        text-shadow:
            0 0 10px rgba(255,0,80,1),
            0 0 25px rgba(255,0,80,0.9),
            0 0 45px rgba(0,170,255,0.8),
            0 0 80px rgba(0,170,255,0.5);
    }
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="honeycomb-bg"></div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="tech-background">

<div class="tech-icon icon1">🤖</div>
<div class="tech-icon icon2">⚡</div>
<div class="tech-icon icon3">💡</div>
<div class="tech-icon icon4">🚀</div>
<div class="tech-icon icon5">🧠</div>
<div class="tech-icon icon6">🌐</div>
<div class="tech-icon icon7">🔬</div>

</div>
""", unsafe_allow_html=True)

# ---------------- SESSION ---------------- #

if "page" not in st.session_state:
    st.session_state.page = "home"

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- SIDEBAR ---------------- #
st.markdown("""
<div class="sidebar-logo">
    <div class="logo-box">
        <div class="logo-ring"></div>
        <div class="logo-ai">M</div>
    </div>
    <div class="logo-text">
        <h1>Megan AI</h1>
        <p>Future Innovation Platform</p>
        <div class="logo-badges">
            <span>AI</span>
            <span>Future</span>
            <span>Innovation</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)
st.sidebar.success("🟢 AI System Online")

if st.sidebar.button("🏠 Home"):
    st.session_state.page = "home"
    st.rerun()

if st.sidebar.button("🤖 Open Chatbot"):
    st.session_state.page = "chat"
    st.rerun()

if st.sidebar.button("🗑 Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# ---------------- HOME PAGE ---------------- #

if st.session_state.page == "home":

    st.markdown("""
    <div style="
        text-align:center;
        padding-top:40px;
        padding-bottom:20px;
    ">
    <div style="
    display:inline-block;
    padding:10px 22px;
    border-radius:40px;
    background:rgba(15,23,42,0.65);
    border:1px solid rgba(255,0,80,0.25);
    color:#f43f5e;
    font-size:13px;
    font-weight:700;
    letter-spacing:2px;
    margin-bottom:22px;
    backdrop-filter:blur(12px);
">
✦ NEXT GEN AI PLATFORM
</div>
   <h1 style="
    font-size:82px;
    font-weight:900;
    line-height:1.05;
    letter-spacing:-2px;
    text-align:center;
    font-family:'Poppins', sans-serif;
    background:linear-gradient(
        180deg,
        #ffffff 0%,
        #f3f4f6 35%,
        #d1d5db 100%
    );
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
    text-shadow:
        0 0 10px rgba(255,0,80,0.18),
        0 0 25px rgba(0,0,0,0.45);
    margin-bottom:18px;
">
AI Patent <br>
Idea Generator
</h1>
    <p style="
        font-size:24px;
        color:#cbd5e1;
        max-width:950px;
        margin:auto;
        line-height:1.8;
    ">
    Generate futuristic patent ideas, refine innovations, and explore next-generation technologies using Artificial Intelligence.
    </p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns([1,2,1])

    with c2:

        if st.button("🚀 Start Chatting", use_container_width=True):

            st.session_state.page = "chat"

            st.rerun()

    st.markdown("<br><br>", unsafe_allow_html=True)

    left, right = st.columns([1.5,1])

    with left:

        st.markdown("""
        <div class="feature-card" style="height:320px;">

        <h1 style="font-size:60px;">💡</h1>

        <h1 style="font-size:42px;">
        AI Innovation Engine
        </h1>

        <p style="
            font-size:18px;
            line-height:1.9;
            color:#cbd5e1;
        ">

        Generate futuristic patent concepts across AI, robotics, cybersecurity, healthcare, transportation, and smart technologies using advanced AI reasoning.

        </p>

        </div>
        """, unsafe_allow_html=True)
    with right:

        st.markdown("""
        <div class="feature-card" style="height:150px; margin-bottom:20px;">

        <h2>⚡ Real-Time AI</h2>

        <p>
        Lightning-fast AI patent generation system.
        </p>

        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card" style="height:150px;">

        <h2>📄 PDF Reports</h2>

        <p>
        Download structured patent documents instantly.
        </p>

        </div>
        """, unsafe_allow_html=True)


    # STATS

    st.markdown("<br><br>", unsafe_allow_html=True)

    st.markdown("""
    <h1 style="text-align:center;">
    📊 Platform Statistics
    </h1>
    """, unsafe_allow_html=True)

    s1, s2, s3, s4 = st.columns(4)

    with s1:
        st.markdown("""
        <div class="feature-card" style="text-align:center;">
        <h1>12K+</h1>
        <p>Patent Ideas</p>
        </div>
        """, unsafe_allow_html=True)

    with s2:
        st.markdown("""
        <div class="feature-card" style="text-align:center;">
        <h1>5K+</h1>
        <p>Users</p>
        </div>
        """, unsafe_allow_html=True)

    with s3:
        st.markdown("""
        <div class="feature-card" style="text-align:center;">
        <h1>98%</h1>
        <p>AI Accuracy</p>
        </div>
        """, unsafe_allow_html=True)

    with s4:
        st.markdown("""
        <div class="feature-card" style="text-align:center;">
        <h1>24/7</h1>
        <p>Availability</p>
        </div>
        """, unsafe_allow_html=True)

    # TECHNOLOGIES
    st.markdown("<br><br>", unsafe_allow_html=True)

    st.markdown("""
    <h1 style="text-align:center;">
    ⚙️ Technologies Used
    </h1>
    """, unsafe_allow_html=True)

    t1, t2, t3, t4 = st.columns(4)

    with t1:
        st.markdown("""
        <div class="feature-card" style="text-align:center;">
        <h1>🐍</h1>
        <h2>Python</h2>
        </div>
        """, unsafe_allow_html=True)

    with t2:
        st.markdown("""
        <div class="feature-card" style="text-align:center;">
        <h1>🎨</h1>
        <h2>Streamlit</h2>
        </div>
        """, unsafe_allow_html=True)

    with t3:
        st.markdown("""
        <div class="feature-card" style="text-align:center;">
        <h1>🤖</h1>
        <h2>Groq AI</h2>
        </div>
        """, unsafe_allow_html=True)

    with t4:
        st.markdown("""
        <div class="feature-card" style="text-align:center;">
        <h1>📄</h1>
        <h2>FPDF</h2>
        </div>
        """, unsafe_allow_html=True)

    # ABOUT

    st.markdown("<br><br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="feature-card">

    <h1 style="text-align:center;">
    📘 About The Project
    </h1>

    <p style="
        font-size:18px;
        line-height:2;
        color:#cbd5e1;
    ">

    The AI Patent Idea Generator is an intelligent innovation platform designed to help students, researchers, startups, and organizations generate futuristic patent ideas using Artificial Intelligence.

    The system combines conversational AI, innovation assistance, patent brainstorming, and modern UI/UX principles into a single intelligent platform.

    </p>

    </div>
    """, unsafe_allow_html=True)

# ---------------- CHATBOT PAGE ---------------- #

if st.session_state.page == "chat":

    # HERO SECTION

    st.markdown("""
    <div class="hero-container">
        <div class="hero-badge">
            ⚡ NEXT-GEN AI PLATFORM
        </div>
        <h1 class="main-hero-title">
            🤖 Megan <span class="green-ai">AI</span>
        </h1>
        <p class="hero-subtitle">
            Your futuristic AI innovation assistant for patents,
            inventions, startup ideas, advanced technologies,
            and next-generation solutions.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # FEATURE CARDS

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
    <div class="feature-card" style="text-align:center; min-height:320px; padding:35px;">

    <div style="font-size:55px;">💡</div>

    <h2 style="font-size:36px; margin-top:20px;">
    Patent Generator
    </h2>

    <p style="color:#cbd5e1; line-height:2; font-size:18px; margin-top:20px;">
    Generate futuristic inventions and innovative patent concepts instantly.
    </p>

    </div>
    """, unsafe_allow_html=True)
    with c2:
        st.markdown("""
    <div class="feature-card" style="text-align:center; min-height:320px; padding:35px;">

    <div style="font-size:55px;">🧠</div>

    <h2 style="font-size:36px; margin-top:20px;">
    AI Brainstorming
    </h2>

    <p style="color:#cbd5e1; line-height:2; font-size:18px; margin-top:20px;">
    Improve startup ideas, technologies, and real-world innovation systems.
    </p>

    </div>
    """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
    <div class="feature-card" style="text-align:center; min-height:320px; padding:35px;">

    <div style="font-size:55px;">🚀</div>

    <h2 style="font-size:36px; margin-top:20px;">
    Future Technology
    </h2>

    <p style="color:#cbd5e1; line-height:2; font-size:18px; margin-top:20px;">
    Explore robotics, AI systems, cybersecurity, and futuristic concepts.
    </p>

    </div>
    """, unsafe_allow_html=True)

    # QUICK ACTIONS

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <h2 style="
        text-align:center;
        margin-bottom:25px;
    ">
    ⚡ Quick Inspiration
    </h2>
    """, unsafe_allow_html=True)

    q1, q2, q3, q4 = st.columns(4)

    with q1:
        if st.button("🤖 AI Startup Idea", use_container_width=True):
            prompt = "Generate an AI startup patent idea"

    with q2:
        if st.button("🏥 Healthcare Innovation", use_container_width=True):
            prompt = "Generate a futuristic healthcare invention"

    with q3:
        if st.button("🌱 Smart Agriculture", use_container_width=True):
            prompt = "Generate an agriculture technology patent"

    with q4:
        if st.button("🛡 Cybersecurity System", use_container_width=True):
            prompt = "Generate a cybersecurity innovation"

    st.markdown("<br><br>", unsafe_allow_html=True)

    # Display Previous Messages

    for msg in st.session_state.messages:

        with st.chat_message(msg["role"]):

            st.markdown(msg["content"])

    # Chat Input

    # ---------------- CHAT INPUT ---------------- #

    user_text = st.chat_input(
        "Ask anything about patent ideas, innovation, or futuristic technology..."
    )

# Final prompt logic

    if user_text:

        prompt = user_text

    elif "prompt" in locals():

        prompt = prompt

    else:

        prompt = None
    # AI RESPONSE

    if prompt:

        st.session_state.messages.append(
                {
                    "role": "user",
                    "content": prompt
                }
        )

        with st.chat_message("user"):

                st.markdown(prompt)

        with st.chat_message("assistant"):

                with st.spinner("🤖 AI is generating futuristic innovations..."):

                    full_prompt = f"""
    You are Megan AI — a highly intelligent futuristic AI assistant focused on innovation, technology, startups, learning, and patents.

    PERSONALITY:
    - smart
    - futuristic
    - conversational
    - engaging
    - logical
    - professional
    - creative
    - human-like
    - Gaming focused
    - Funny

    RESPONSE STYLE:

    1. Make responses visually clean and easy to read.

    2. Use:
    - headings
    - bullet points
    - spacing
    - short paragraphs
    - selective emojis
    - different fonts

    3. IMPORTANT:
    Use emojis naturally where appropriate.
    DO NOT overuse them.

    Examples:
    🚀 for innovation
    💡 for ideas
    🧠 for learning
    ⚡ for important tips
    🔒 for cybersecurity
    📈 for growth
    🤖 for AI
    🌍 for global impact

    4. Avoid giant walls of text.

    5. Break long explanations into sections.

    6. Highlight important points clearly.

    7. For learning roadmaps:
    - use phases
    - timelines
    - structured bullets
    - clean formatting

    8. For technical explanations:
    - explain step-by-step
    - make it beginner friendly
    - keep logical depth
    - make it funny for user's fun

    9. For casual conversation:
    - keep replies natural and concise

    10. For innovation or patent requests:
    - sound futuristic and exciting
    - provide structured professional responses

    11. VERY IMPORTANT FORMATTING RULES:

    - Always use proper spacing between sections.
    - Always leave an empty line between headings and paragraphs.
    - Always use markdown formatting properly.
    - Never compress everything into one paragraph.
    - Never write headings inline with text.
    - Keep responses visually clean like ChatGPT.

    CORRECT FORMAT EXAMPLE:

    # Title

    ## Introduction

    Text here...

    ## Key Features

    - Feature 1
    - Feature 2
    - Feature 3

    ## Applications

    Text here...

    ## Conclusion

    Final thoughts here...

    12. Make responses feel premium and interactive.

    13. Never make responses visually boring.

    14. Prioritize readability and clarity.

    IMPORTANT:
    - Be concise when possible.
    - Be detailed when necessary.
    - Always make responses visually appealing.

    IMPORTANT:
    Generate beautifully formatted markdown responses with proper paragraphs, spacing, bullets, and headings exactly like ChatGPT responses.

    User Message:
    {prompt}
    """   

                    response = client.chat.completions.create(
                        model="llama-3.3-70b-versatile",
                        messages=[
                            {
                                "role": "user",
                                "content": full_prompt
                            }
                        ]
                    )

                    ai_response = response.choices[0].message.content

                    message_placeholder = st.empty()

                    typed_text = ""

                    for char in ai_response:

                        typed_text += char

                        message_placeholder.markdown(typed_text)

                        time.sleep(0.001)

                # Show PDF only for detailed patent responses
                    # Show PDF only for real patent/invention requests

                    pdf_keywords = [
                        "generate",
                        "create",
                        "patent",
                        "idea",
                        "innovation",
                        "invention",
                        "proposal",
                        "solution",
                        "technology"
                    ]

                    if (
                        len(ai_response) > 700 and
                        any(word in prompt.lower() for word in pdf_keywords)
                    ):

                        pdf_file = create_pdf(ai_response)

                        st.download_button(
                            label="📄 Download Patent PDF",
                            data=pdf_file,
                            file_name="patent_idea.pdf",
                            mime="application/pdf"
                        )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": ai_response
            }
        )

            
