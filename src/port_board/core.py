"""Core logic for ARA 2026 — Port Automation Board (standard library only)."""
import math

DEMO_ITEMS = [{'name': 'Lane A1', 'cycle_s': 95, 'queue_containers': 42, 'agv_count': 6, 'battery_pct': 88}, {'name': 'Lane A2', 'cycle_s': 110, 'queue_containers': 67, 'agv_count': 4, 'battery_pct': 61}, {'name': 'Lane B1', 'cycle_s': 80, 'queue_containers': 25, 'agv_count': 8, 'battery_pct': 93}, {'name': 'Lane B2', 'cycle_s': 130, 'queue_containers': 90, 'agv_count': 3, 'battery_pct': 38}, {'name': 'Lane C1', 'cycle_s': 100, 'queue_containers': 51, 'agv_count': 5, 'battery_pct': 74}]

def clamp(v, lo=0.0, hi=100.0):
    return max(lo, min(hi, v))

def band(score):
    if score >= 80: return "good"
    if score >= 60: return "watch"
    if score >= 40: return "alert"
    return "critical"

def result(item, score, primary, secondary, note):
    score = round(clamp(score), 2)
    return {"name": str(item.get("name", "?")), "score": score, "band": band(score),
            "primary": primary, "secondary": secondary, "note": note}

def evaluate(items):
    """Board yard lanes: crane- vs AGV-limited throughput and queue clearing."""
    out = []
    for it in items:
        cycle = float(it.get("cycle_s", 0)); queue = float(it.get("queue_containers", 0))
        agvs = float(it.get("agv_count", 0)); battery = float(it.get("battery_pct", 0))
        crane = 3600 / cycle if cycle > 0 else 0.0
        supply = agvs * 12
        throughput = min(crane, supply)
        clear = queue / throughput * 60 if throughput > 0 else 0.0
        score = clamp(45 + throughput * 0.9 - queue * 0.35 + (battery - 50) * 0.25)
        if battery < 40:
            score = min(score, 39.0); note = "charge AGVs: battery critical"
        elif supply < crane:
            note = "AGV-limited lane"
        else:
            note = "crane-limited lane"
        out.append(result(it, score, round(throughput, 2), round(clear, 2), note))
    return out

def summarize(results):
    count = len(results)
    avg = round(sum(r["score"] for r in results) / count, 2) if count else 0.0
    alerts = sum(1 for r in results if r["band"] in ("alert", "critical"))
    worst = min(results, key=lambda r: r["score"])["name"] if results else "-"
    return {"count": count, "avg_score": avg, "alerts": alerts, "worst": worst}

def payload(items):
    results = evaluate(items)
    return {"items": results, "summary": summarize(results)}

def demo_payload():
    return payload(DEMO_ITEMS)

def demo_text():
    p = demo_payload(); s = p["summary"]
    lines = [f"ARA 2026 — Port Automation Board (demo, 2026-12-18)"]
    for r in p["items"]:
        lines.append(f"- {r['name']:<18} score {r['score']:6.1f}  {r['band']:<8} "
                     f"moves/h {r['primary']:7.1f}  clear queue (min) {r['secondary']:7.1f}  {r['note']}")
    lines.append(f"{s['count']} items · avg score {s['avg_score']:.1f} · {s['alerts']} alerts · worst {s['worst']}")
    return "\n".join(lines)

def grafico_svg(results=None):
    if results is None:
        results = demo_payload()["items"]
    height = 64 + len(results) * 44
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 {height}" font-family="sans-serif">',
             f'<rect width="720" height="{height}" fill="#0b1020"/>',
             f'<text x="24" y="34" fill="#e8eefc" font-size="19" font-weight="bold">ARA 2026 — score by item</text>']
    for i, r in enumerate(results):
        y = 56 + i * 44
        name = r["name"].replace("&", "&amp;").replace("<", "&lt;")
        width = max(0.0, min(100.0, r["score"])) * 4.2
        parts.append(f'<text x="24" y="{y + 16}" fill="#a8b6d4" font-size="14">{name}</text>')
        parts.append(f'<rect x="210" y="{y}" width="{width:.1f}" height="20" rx="6" fill="#f87171"/>')
        parts.append(f'<text x="{218 + width:.1f}" y="{y + 16}" fill="#e8eefc" font-size="14">{r["score"]:.1f}</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"
