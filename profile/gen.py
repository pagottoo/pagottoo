#!/usr/bin/env python3
"""Generates the SVG assets used by README.md. Run: python3 profile/gen.py"""
import textwrap
from html import escape
from pathlib import Path
from xml.dom import minidom

OUT = Path(__file__).parent
BG, CARD, LINE = "#0b0f17", "#111722", "#222b3a"
TEXT, SOFT, MUTED = "#e6e9ef", "#b4bccb", "#7f8a9c"
BLUE, AMBER, GREEN = "#6ea8fe", "#f2b84b", "#4ade80"
SANS = "'Segoe UI',Inter,Roboto,'Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','SF Mono',Menlo,Consolas,monospace"

# Nothing starts hidden: animations only add motion, so static renderers still show everything.


def t(x, y, s, size, fill=TEXT, font=SANS, weight=400, anchor="start", spacing=0):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" letter-spacing="{spacing}">{escape(s)}</text>')


def svg(name, w, h, title, body):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'role="img"><title>{escape(title)}</title>{body}</svg>\n')
    minidom.parseString(doc)  # self-check: every asset must be well-formed XML
    (OUT / name).write_text(doc)


def header():
    w, h = 1200, 300
    rows = [("platform", "kubernetes · talos"), ("code", "go · java · python"),
            ("practice", "sre · gitops · o11y"), ("lab", "proxmox · iot · ads-b")]
    panel = f'<rect x="800.5" y="62.5" width="336" height="176" rx="10" fill="{CARD}" stroke="{LINE}"/>'
    for i, (k, v) in enumerate(rows):
        y = 100 + i * 38
        panel += t(826, y, k, 13, MUTED, MONO) + t(922, y, v, 13, TEXT, MONO)
        if i:
            panel += f'<line x1="826" y1="{y - 24}" x2="1112" y2="{y - 24}" stroke="{LINE}"/>'
    body = f'''<defs>
<pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="{BLUE}" fill-opacity=".09"/></pattern>
<radialGradient id="g1" cx=".12" cy=".15" r=".6"><stop offset="0" stop-color="{BLUE}" stop-opacity=".22"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>
<radialGradient id="g2" cx=".92" cy=".95" r=".45"><stop offset="0" stop-color="{AMBER}" stop-opacity=".10"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></radialGradient>
<linearGradient id="name" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="{BLUE}"/></linearGradient>
</defs>
<rect width="{w}" height="{h}" rx="14" fill="{BG}"/>
<rect width="{w}" height="{h}" rx="14" fill="url(#dots)"/>
<rect width="{w}" height="{h}" rx="14" fill="url(#g1)"/>
<rect width="{w}" height="{h}" rx="14" fill="url(#g2)"/>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="14" fill="none" stroke="{LINE}"/>
<circle cx="68" cy="58" r="4.5" fill="{GREEN}"><animate attributeName="opacity" values="1;.3;1" dur="2.4s" repeatCount="indefinite"/></circle>
{t(84, 63, "github.com/pagottoo  ·  São Paulo, Brazil", 12.5, MUTED, MONO, spacing=1.2)}
{t(60, 158, "Thiago Pagotto", 76, "url(#name)", SANS, 800, spacing=-2)}
<rect x="64" y="180" width="96" height="4" rx="2" fill="{BLUE}"/>
<rect x="168" y="180" width="28" height="4" rx="2" fill="{AMBER}"/>
{t(64, 224, "Kubernetes Specialist · SRE Leader", 18, TEXT, MONO, 600)}
{t(64, 254, "I help companies through their cloud native and Kubernetes journey.", 15.5, SOFT)}
{panel}'''
    svg("header.svg", w, h, "Thiago Pagotto — Kubernetes Specialist · SRE Leader", body)


def title(slug, num, label, hint):
    body = f'''<rect x=".5" y=".5" width="879" height="45" rx="10" fill="{CARD}" stroke="{LINE}"/>
<rect x="0" y="11" width="4" height="24" rx="2" fill="{BLUE}"/>
{t(22, 28.5, num, 13, BLUE, MONO, 700)}
{t(54, 29, label, 16, TEXT, SANS, 700)}
{t(858, 28, hint, 11, MUTED, MONO, anchor="end", spacing=2)}'''
    svg(f"title-{slug}.svg", 880, 46, f"{num} / {label}", body)


def about():
    bio = ("Site Reliability Engineer and Kubernetes specialist. I design, build and operate "
           "the platforms other teams ship on, and lead the SRE practice that keeps them "
           "reliable. I write mostly Go, with Java and Python where they fit.")
    rows = [("NOW", BLUE, "Kubernetes platform engineering and SRE leadership"),
            ("HOMELAB", AMBER, "Talos Linux cluster on Proxmox, managed with GitOps"),
            ("LEARNING", GREEN, "MBA in Machine Learning Engineering at FIAP · MLOps, vLLM · Rust"),
            ("OFF-HOURS", MUTED, "IoT with ESP32 and MQTT · aviation and ADS-B tracking")]
    lines = textwrap.wrap(bio, 86)
    body = f'<rect x=".5" y=".5" width="879" height="{{h}}" rx="12" fill="{CARD}" stroke="{LINE}"/>'
    y = 50
    for ln in lines:
        body += t(40, y, ln, 17, TEXT)
        y += 28
    body += f'<line x1="40" y1="{y}" x2="840" y2="{y}" stroke="{LINE}"/><rect x="40" y="{y - 2}" width="56" height="4" rx="2" fill="{BLUE}"/>'
    for label, color, value in rows:
        y += 34
        body += (f'<rect x="42" y="{y - 9}" width="8" height="8" fill="{color}" transform="rotate(45 46 {y - 5})"/>'
                 + t(64, y, label, 12, color, MONO, 700, spacing=2) + t(200, y + 1, value, 15.5, TEXT))
    h = y + 34
    svg("about.svg", 880, h, bio, body.replace("{h}", str(h - 1)))


def project(slug, kicker, name, desc, tag, color):
    lines = textwrap.wrap(desc, 48)
    assert len(lines) <= 3, f"{slug}: description does not fit in 3 lines"
    pw = round(len(tag) * 6.8 + 24, 1)
    body = f'''<defs><radialGradient id="gl" cx="1" cy="0" r=".9"><stop offset="0" stop-color="{color}" stop-opacity=".14"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient></defs>
<rect x=".5" y=".5" width="429" height="195" rx="12" fill="{CARD}" stroke="{LINE}"/>
<rect width="430" height="196" rx="12" fill="url(#gl)"/>
{t(24, 36, kicker, 11, color, MONO, 700, spacing=2.2)}
{t(406, 37, "↗", 15, MUTED, SANS, anchor="end")}
{t(24, 68, name, 23, TEXT, SANS, 800)}
{"".join(t(24, 96 + i * 21, ln, 14, SOFT) for i, ln in enumerate(lines))}
<rect x="24.5" y="158.5" width="{pw}" height="22" rx="11" fill="{color}" fill-opacity=".12" stroke="{color}" stroke-opacity=".45"/>
{t(24.5 + pw / 2, 173.5, tag, 11, color, MONO, 600, anchor="middle")}'''
    svg(f"project-{slug}.svg", 430, 196, f"{name}: {desc}", body)


if __name__ == "__main__":
    header()
    for args in [("about", "01", "About", "WHO I AM"), ("projects", "02", "Projects", "OPEN SOURCE"),
                 ("stack", "03", "Stack", "TOOLS"), ("activity", "04", "Activity", "GITHUB"),
                 ("contact", "05", "Contact", "REACH OUT")]:
        title(*args)
    about()
    project("skopos", "TALOS LINUX · WEB CONSOLE", "Skopos",
            "A web console for Talos Linux: the whole fleet in one place, with versions, health, services, logs and etcd.",
            "Go", BLUE)
    project("mlops", "MLOPS · END TO END", "mlops-platform",
            "End-to-end MLOps on Kubernetes: MLflow registry, FastAPI serving, drift monitoring and automatic retraining via Argo CD.",
            "Python", GREEN)
    project("flight-api", "ADS-B · HOME ASSISTANT", "adsb-flight-api",
            "Answers \"which plane is overhead right now\" from local ADS-B data, wired into Home Assistant for voice.",
            "Go", AMBER)
    project("best-sellers", "DATA API · DASHBOARD", "amazon-best-sellers",
            "FastAPI service that collects Amazon's best-selling books, with a Streamlit analytics dashboard, deployed on Kubernetes.",
            "Python", GREEN)
    project("stock", "MACHINE LEARNING · API", "stock-prediction",
            "Stock price forecasting with Keras and TensorFlow, served through FastAPI and Docker.",
            "Python", GREEN)
    project("diabetes", "MACHINE LEARNING · PIPELINE", "diabetes-prediction",
            "ML pipeline with XGBoost, a Postgres data lake and a Streamlit app to import, train and explore.",
            "Python", GREEN)
    project("dns", "CLOUDFLARE · DDNS", "cloudflare-dns-updater",
            "Small Go tool that keeps Cloudflare DNS records pointed at a changing IP, like a DDNS client.",
            "Go", BLUE)
    project("pgdump", "KUBERNETES · BACKUP", "pgdump-k8s-cronjob",
            "Kubernetes CronJob that runs pg_dump and uploads the backup to AWS S3.",
            "Shell", AMBER)
