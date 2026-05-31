# -*- coding: utf-8 -*-
"""PPT Template Service - Beautiful Visual Design"""
from typing import Dict, Any


# SVG Icon Library - Clean line icons
ICONS = {
    "robot": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="16" y="20" width="32" height="28" rx="6"/><circle cx="26" cy="34" r="4" fill="currentColor"/><circle cx="38" cy="34" r="4" fill="currentColor"/><path d="M24 44h16"/><path d="M32 12v8"/><circle cx="32" cy="8" r="4" fill="currentColor"/></svg>""",
    "ai": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M32 8v8M32 48v8M8 32h8M48 32h8"/><circle cx="32" cy="32" r="16"/><circle cx="32" cy="32" r="6" fill="currentColor"/></svg>""",
    "chat": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M8 12h48a4 4 0 014 4v28a4 4 0 01-4 4H44L28 56 12 48V16a4 4 0 014-4z"/></svg>""",
    "doc": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 8h28l12 12v36a4 4 0 01-4 4H12a4 4 0 01-4-4V12a4 4 0 014-4z"/><path d="M40 8v12h12"/><path d="M20 28h24M20 38h24M20 48h12"/></svg>""",
    "art": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="24" cy="24" r="8"/><path d="M56 56c0-17.6-14.4-32-32-32S8 22.4 8 40"/><path d="M56 56c0-8.8-3.6-16-8-16s-8 7.2-8 16"/><path d="M40 8v8M36 12h8"/></svg>""",
    "mic": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M24 8v24a8 8 0 008 8h0a8 8 0 008-8V8"/><path d="M12 28h4a12 12 0 0012-12v-4a20 20 0 0116-19.7"/><path d="M52 28h-4a12 12 0 00-12-12v-4a20 20 0 00-16-19.7"/><path d="M24 52h16v8H24z"/><path d="M20 60h24"/></svg>""",
    "search": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="28" cy="28" r="16"/><path d="M40 40l16 16"/></svg>""",
    "mode": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="8" width="20" height="20" rx="4"/><rect x="36" y="8" width="20" height="20" rx="4"/><rect x="8" y="36" width="20" height="20" rx="4"/><rect x="36" y="36" width="20" height="20" rx="4"/></svg>""",
    "x": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M16 16l32 32M48 16L16 48"/></svg>""",
    "ok": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 32l14 14 26-26"/></svg>""",
    "alert": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M32 8L4 56h56L32 8z"/><path d="M32 24v16"/><circle cx="32" cy="48" r="3" fill="currentColor"/></svg>""",
    "upload": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M32 52V20M20 32l12-12 12 12"/><path d="M8 44v8a4 4 0 004 4h40a4 4 0 004-4v-8"/></svg>""",
    "download": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M32 12v40M20 32l12 12 12-12"/><path d="M8 44v8a4 4 0 004 4h40a4 4 0 004-4v-8"/></svg>""",
    "news": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M8 8h48a4 4 0 014 4v40a4 4 0 01-4 4H8a4 4 0 01-4-4V12a4 4 0 014-4z"/><path d="M16 16h8M16 24h20M16 32h24M16 40h16M40 16h8v20h-8z"/></svg>""",
    "data": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M8 8h48v48H8z"/><path d="M8 48l16-16 12 12 12-24 8 12"/></svg>""",
    "trend": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M8 48h48"/><path d="M48 48l-8-8 8 8-16-24 8-16h-16l8 16"/></svg>""",
    "list": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h32M12 32h32M12 44h32"/><circle cx="20" cy="20" r="4" fill="currentColor"/><circle cx="20" cy="32" r="4" fill="currentColor"/><circle cx="20" cy="44" r="4" fill="currentColor"/></svg>""",
    "trash": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 16h40l-4 32a4 4 0 01-4 4H20a4 4 0 01-4-4L12 16z"/><path d="M24 16V12a4 4 0 014-4h8a4 4 0 014 4v4"/><path d="M8 16h48"/></svg>""",
    "new": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="32" r="24"/><path d="M32 20v24M20 32h24"/></svg>""",
    "bookmark": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 8h40v44l-20-12-20 12V8z"/></svg>""",
    "copy": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="20" y="20" width="24" height="28" rx="4"/><path d="M16 44V12a4 4 0 014-4h28a4 4 0 014 4v28"/></svg>""",
    "refresh": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M48 32a16 16 0 01-16 16H20"/><path d="M16 32a16 16 0 0116-16h12"/><path d="M12 28l4-8 4 8M52 36l-4 8-4-8"/></svg>""",
    "star": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M32 8l7 15h16l-13 10 5 16-15-11-15 11 5-16-13-10h16z"/></svg>""",
    "share": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="48" cy="16" r="8"/><circle cx="16" cy="32" r="8"/><circle cx="48" cy="48" r="8"/><path d="M24 28l16-8M24 40l16 8"/></svg>""",
    "settings": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="32" r="12"/><path d="M32 8v8M32 48v8M8 32h8M48 32h8"/></svg>""",
    "book": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 8h36a4 4 0 014 4v44H12V8z"/><path d="M12 8h36a4 4 0 014 4v44"/><path d="M48 8v52"/><path d="M12 16h8M12 24h8M12 32h8"/></svg>""",
    "work": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="24" width="48" height="28" rx="4"/><path d="M8 32h48"/><path d="M24 24V16a8 8 0 018-8h0a8 8 0 018 8v8"/></svg>""",
    "arrow": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M8 32h48M40 16l16 16-16 16"/></svg>""",
    "target": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="32" r="24"/><circle cx="32" cy="32" r="16"/><circle cx="32" cy="32" r="8"/><circle cx="32" cy="32" r="2" fill="currentColor"/></svg>""",
    "style": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="20" cy="28" r="8"/><circle cx="44" cy="28" r="8"/><path d="M12 48c0-8.8 9-16 20-16s20 7.2 20 16"/></svg>""",
    "palette": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="32" cy="36" rx="24" ry="20"/><circle cx="20" cy="32" r="4" fill="currentColor"/><circle cx="44" cy="32" r="4" fill="currentColor"/><circle cx="32" cy="24" r="4" fill="currentColor"/><circle cx="32" cy="44" r="4" fill="currentColor"/></svg>""",
    "case": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="16" width="48" height="36" rx="4"/><path d="M8 24h48"/><path d="M24 16v-4a8 8 0 018-8h0a8 8 0 018 8v4"/></svg>""",
    "plus": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M32 12v40M12 32h40"/></svg>""",
    "star_full": """<svg viewBox="0 0 64 64" fill="currentColor" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M32 8l7 15h16l-13 10 5 16-15-11-15 11 5-16-13-10h16z"/></svg>""",
    "detail": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="32" r="24"/><path d="M32 20v8l6 6"/><path d="M24 44h16"/></svg>""",
    "reply": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M8 32l16-16v8h24a8 8 0 018 8v16h-8v-16H24v8L8 32z"/></svg>""",
    "q": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="32" r="20"/><path d="M32 24v4a4 4 0 014 4h4a8 8 0 00-8-8v-4"/><circle cx="28" cy="40" r="3" fill="currentColor"/></svg>""",
    "a": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M8 44l16-24h16l16 24"/><path d="M16 44l8-12 8 12"/><path d="M24 24l16 0"/></svg>""",
}


def get_icon(name: str) -> str:
    """Get SVG icon by name"""
    return ICONS.get(name, "")


class TemplateService:
    """PPT Template Rendering Service - Beautiful Visual Version"""

    @staticmethod
    def render_slide(slide_data: Dict[str, Any]) -> str:
        """Render a single slide to beautiful standalone HTML"""
        layout = slide_data.get("layout", "single_column")
        title = slide_data.get("title", {})
        content = slide_data.get("content", {})
        slide_id = slide_data.get("id", "slide")

        # Get layout HTML
        layout_html = TemplateService._render_layout(layout, content)

        # Build title HTML
        title_html = TemplateService._build_title(title, layout)

        # Build full HTML
        return TemplateService._build_full_html(slide_id, layout, title_html, layout_html)

    @staticmethod
    def _build_title(title: Dict[str, str], layout: str) -> str:
        """Build title HTML"""
        primary = title.get("primary", "")
        secondary = title.get("secondary", "")

        if layout in ["cover", "cta"]:
            return ""

        title_html = '<div class="slide-header">'
        title_html += f'<h1 class="slide-title">{primary}'
        if secondary:
            title_html += f'<span class="slide-subtitle">{secondary}</span>'
        title_html += '</h1></div>'

        return title_html

    @staticmethod
    def _build_full_html(slide_id: str, layout: str, title_html: str, content_html: str) -> str:
        """Build complete slide HTML"""

        return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{slide_id}</title>
        <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}

        body {{
            font-family: 'Microsoft YaHei', 'PingFang SC', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: #f0f2f5;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            padding: 0;
            margin: 0;
        }}

        /* SVG Icon Base Styles */
        .icon {{
            display: inline-block;
            width: 48px;
            height: 48px;
        }}
        .icon-large {{
            width: 80px;
            height: 80px;
        }}
        .icon-small {{
            width: 32px;
            height: 32px;
        }}
        .icon svg {{
            width: 100%;
            height: 100%;
        }}

        .slide {{
            width: 1280px;
            height: 720px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 20px;
            box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
            position: relative;
            overflow: hidden;
            color: white;
        }}

        .slide::before {{
            content: '';
            position: absolute;
            top: -50%;
            right: -50%;
            width: 100%;
            height: 100%;
            background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 60%);
            pointer-events: none;
        }}

        .slide::after {{
            content: '';
            position: absolute;
            bottom: -30%;
            left: -30%;
            width: 80%;
            height: 80%;
            background: radial-gradient(circle, rgba(240,147,251,0.15) 0%, transparent 50%);
            pointer-events: none;
        }}

        .slide-deco {{
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 4px;
            background: linear-gradient(90deg, transparent, rgba(255,255,255,0.5), transparent);
        }}

        .slide-header {{
            position: relative;
            z-index: 10;
            padding: 40px 60px 20px;
        }}

        .slide-title {{
            font-size: 42px;
            font-weight: 800;
            margin-bottom: 8px;
            line-height: 1.2;
        }}

        .slide-subtitle {{
            display: block;
            font-size: 18px;
            font-weight: 400;
            opacity: 0.8;
            margin-top: 4px;
            font-style: italic;
        }}

        .slide-content {{
            position: relative;
            z-index: 10;
            padding: 20px 60px 60px;
            height: calc(100% - 140px);
        }}

        /* ========== Cover Layout ========== */
        .slide.cover {{
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            text-align: center;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }}

        .slide.cover::before {{
            width: 200%;
            height: 200%;
            top: -100%;
            right: -100%;
            background: radial-gradient(circle at 30% 30%, rgba(255,255,255,0.15) 0%, transparent 40%);
        }}

        .cover-icon {{
            font-size: 80px;
            margin-bottom: 30px;
        }}

        .cover-title {{
            font-size: 56px;
            font-weight: 900;
            margin-bottom: 20px;
            text-shadow: 0 4px 20px rgba(0,0,0,0.3);
        }}

        .cover-subtitle {{
            font-size: 24px;
            opacity: 0.9;
            margin-bottom: 30px;
        }}

        .cover-footer {{
            margin-top: 40px;
        }}

        .cover-author {{
            font-size: 20px;
            opacity: 0.95;
            margin-bottom: 8px;
        }}

        .cover-org {{
            font-size: 16px;
            opacity: 0.85;
        }}

        /* ========== Cards Grid ========== */
        .cards-grid {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 20px;
            height: 100%;
            align-content: center;
        }}

        .card {{
            background: rgba(255,255,255,0.95);
            border-radius: 16px;
            padding: 24px;
            color: #1e293b;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        }}

        .card-icon {{
            font-size: 36px;
            margin-bottom: 12px;
        }}

        .card h3 {{
            font-size: 20px;
            font-weight: 700;
            margin-bottom: 8px;
        }}

        .card p {{
            font-size: 14px;
            color: #64748b;
            line-height: 1.5;
        }}

        /* ========== Comparison Layout ========== */
        .comparison-grid {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 30px;
            height: 100%;
            align-items: center;
        }}

        .comparison-box {{
            background: rgba(255,255,255,0.95);
            border-radius: 20px;
            padding: 30px;
            color: #1e293b;
            box-shadow: 0 15px 35px rgba(0,0,0,0.15);
            text-align: center;
        }}

        .comparison-box.bad {{
            border: 3px solid #ef4444;
        }}

        .comparison-box.good {{
            border: 3px solid #22c55e;
        }}

        .comparison-icon {{
            font-size: 48px;
            margin-bottom: 16px;
        }}

        .comparison-box h3 {{
            font-size: 24px;
            font-weight: 700;
            margin-bottom: 16px;
        }}

        .comparison-example {{
            background: #f8fafc;
            border-radius: 12px;
            padding: 16px;
            font-size: 16px;
            font-style: italic;
            margin-bottom: 12px;
            color: #475569;
        }}

        .comparison-result {{
            font-size: 14px;
            color: #64748b;
        }}

        /* ========== Callout Layout ========== */
        .callout-container {{
            display: flex;
            flex-direction: column;
            gap: 20px;
            height: 100%;
            justify-content: center;
        }}

        .callout-box {{
            background: linear-gradient(135deg, #f59e0b 0%, #f97316 100%);
            border-radius: 24px;
            padding: 40px;
            text-align: center;
            box-shadow: 0 20px 40px rgba(245,158,11,0.3);
        }}

        .callout-icon {{
            font-size: 56px;
            margin-bottom: 16px;
        }}

        .callout-quote {{
            font-size: 36px;
            font-weight: 800;
            margin-bottom: 12px;
        }}

        .callout-subtext {{
            font-size: 18px;
            opacity: 0.9;
        }}

        .callout-examples {{
            display: flex;
            flex-direction: column;
            gap: 12px;
        }}

        .example-item {{
            background: rgba(255,255,255,0.95);
            border-radius: 12px;
            padding: 16px 24px;
            color: #1e293b;
            font-size: 16px;
            border-left: 4px solid #f59e0b;
            box-shadow: 0 4px 15px rgba(0,0,0,0.08);
        }}

        /* ========== Flowchart Layout ========== */
        .flowchart-container {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            height: 100%;
            padding: 20px 0;
        }}

        .flow-step {{
            background: rgba(255,255,255,0.95);
            border-radius: 16px;
            padding: 24px;
            color: #1e293b;
            text-align: center;
            flex: 1;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            position: relative;
        }}

        .flow-step::after {{
            content: '+';
            position: absolute;
            right: -24px;
            top: 50%;
            transform: translateY(-50%);
            font-size: 24px;
            color: white;
            font-weight: bold;
        }}

        .flow-step:last-child::after {{
            display: none;
        }}

        .step-number {{
            width: 48px;
            height: 48px;
            background: linear-gradient(135deg, #10b981 0%, #059669 100%);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 0 auto 16px;
            font-size: 20px;
            color: white;
            font-weight: 700;
        }}

        .flow-step h4 {{
            font-size: 20px;
            font-weight: 700;
            margin-bottom: 8px;
        }}

        .flow-step p {{
            font-size: 14px;
            color: #64748b;
        }}

        /* ========== Before-After Layout ========== */
        .before-after-container {{
            display: flex;
            align-items: center;
            gap: 30px;
            height: 100%;
            justify-content: center;
        }}

        .ba-box {{
            background: rgba(255,255,255,0.95);
            border-radius: 20px;
            padding: 30px;
            color: #1e293b;
            box-shadow: 0 15px 35px rgba(0,0,0,0.15);
            flex: 1;
        }}

        .ba-box.before {{
            border: 3px solid #f59e0b;
        }}

        .ba-box.after {{
            border: 3px solid #10b981;
        }}

        .ba-box h3 {{
            font-size: 20px;
            font-weight: 700;
            margin-bottom: 12px;
            display: flex;
            align-items: center;
            gap: 10px;
        }}

        .ba-box p {{
            font-size: 16px;
            line-height: 1.6;
            margin-bottom: 8px;
        }}

        .ba-box .issue {{
            color: #dc2626;
            font-size: 14px;
        }}

        .ba-box .improvement {{
            color: #059669;
            font-size: 14px;
        }}

        .ba-arrow {{
            font-size: 48px;
            color: white;
        }}

        /* ========== Feature Layout ========== */
        .feature-container {{
            display: flex;
            flex-direction: column;
            gap: 20px;
            height: 100%;
        }}

        .feature-icon {{
            font-size: 64px;
            text-align: center;
            margin-bottom: 10px;
        }}

        .feature-steps {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 20px;
            flex: 1;
        }}

        .feature-step {{
            background: rgba(255,255,255,0.95);
            border-radius: 16px;
            padding: 24px;
            color: #1e293b;
            text-align: center;
            box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        }}

        .feature-step-icon {{
            font-size: 32px;
            margin-bottom: 12px;
        }}

        .feature-step h4 {{
            font-size: 18px;
            font-weight: 700;
            margin-bottom: 8px;
        }}

        .feature-step p {{
            font-size: 14px;
            color: #64748b;
        }}

        /* ========== Table Layout ========== */
        .table-container {{
            background: rgba(255,255,255,0.95);
            border-radius: 20px;
            padding: 30px;
            color: #1e293b;
            box-shadow: 0 15px 35px rgba(0,0,0,0.15);
            height: 100%;
        }}

        .data-table {{
            width: 100%;
            border-collapse: collapse;
        }}

        .data-table th {{
            background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%);
            color: white;
            padding: 16px;
            font-size: 18px;
            font-weight: 600;
            text-align: left;
        }}

        .data-table th:first-child {{
            border-radius: 12px 0 0 0;
        }}

        .data-table th:last-child {{
            border-radius: 0 12px 0 0;
        }}

        .data-table td {{
            padding: 14px 16px;
            font-size: 15px;
            border-bottom: 1px solid #e2e8f0;
        }}

        .data-table tr:nth-child(even) {{
            background: #f8fafc;
        }}

        /* ========== Formula Layout ========== */
        .formula-container {{
            display: flex;
            flex-direction: column;
            gap: 20px;
            height: 100%;
            justify-content: center;
        }}

        .formula-main {{
            background: linear-gradient(135deg, #8b5cf6 0%, #6d28d9 100%);
            border-radius: 20px;
            padding: 30px;
            text-align: center;
            box-shadow: 0 15px 35px rgba(139,92,246,0.3);
        }}

        .formula-text {{
            font-size: 32px;
            font-weight: 800;
        }}

        .formula-elements {{
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 16px;
        }}

        .formula-elem {{
            background: rgba(255,255,255,0.95);
            border-radius: 16px;
            padding: 20px;
            text-align: center;
            color: #1e293b;
            box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        }}

        .elem-icon {{
            font-size: 32px;
            margin-bottom: 8px;
        }}

        .formula-elem h4 {{
            font-size: 16px;
            font-weight: 700;
            margin-bottom: 4px;
        }}

        .elem-example {{
            font-size: 13px;
            color: #64748b;
        }}

        /* ========== Tip Box Layout ========== */
        .tip-container {{
            display: flex;
            flex-direction: column;
            gap: 20px;
            height: 100%;
        }}

        .tip-header {{
            background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%);
            border-radius: 20px;
            padding: 24px 30px;
            display: flex;
            align-items: center;
            gap: 16px;
        }}

        .tip-icon {{
            font-size: 40px;
        }}

        .tip-header h3 {{
            font-size: 24px;
            color: white;
        }}

        .tip-benefits {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 16px;
        }}

        .benefit-item {{
            background: rgba(255,255,255,0.95);
            border-radius: 12px;
            padding: 16px;
            display: flex;
            align-items: center;
            gap: 12px;
            color: #1e293b;
            box-shadow: 0 4px 15px rgba(0,0,0,0.08);
        }}

        .benefit-icon {{
            font-size: 24px;
        }}

        .tip-footer {{
            background: #f0f9ff;
            border-radius: 12px;
            padding: 16px;
            text-align: center;
            color: #0369a1;
            font-size: 15px;
        }}

        /* ========== Checklist Layout ========== */
        .checklist-container {{
            display: flex;
            flex-direction: column;
            gap: 16px;
            height: 100%;
        }}

        .checklist-icon {{
            font-size: 48px;
            text-align: center;
            margin-bottom: 8px;
        }}

        .checklist-items {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 16px;
        }}

        .checklist-item {{
            background: rgba(255,255,255,0.95);
            border-radius: 16px;
            padding: 20px;
            text-align: center;
            color: #1e293b;
            box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        }}

        .check-icon {{
            font-size: 28px;
            margin-bottom: 8px;
        }}

        .checklist-item h4 {{
            font-size: 16px;
            font-weight: 700;
            margin-bottom: 4px;
        }}

        .checklist-item p {{
            font-size: 13px;
            color: #64748b;
        }}

        /* ========== Pros-Cons Layout ========== */
        .pros-cons-container {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 30px;
            height: 100%;
            align-items: center;
        }}

        .pros-box, .cons-box {{
            background: rgba(255,255,255,0.95);
            border-radius: 20px;
            padding: 30px;
            color: #1e293b;
            box-shadow: 0 15px 35px rgba(0,0,0,0.15);
        }}

        .pros-box {{
            border: 3px solid #22c55e;
        }}

        .cons-box {{
            border: 3px solid #f59e0b;
        }}

        .pros-cons-header {{
            display: flex;
            align-items: center;
            gap: 12px;
            margin-bottom: 16px;
        }}

        .pros-cons-header h3 {{
            font-size: 22px;
            font-weight: 700;
        }}

        .pros-cons-header span {{
            font-size: 28px;
        }}

        .pros-cons-container ul {{
            list-style: none;
        }}

        .pros-cons-container li {{
            font-size: 16px;
            padding: 10px 0;
            border-bottom: 1px solid #e2e8f0;
            display: flex;
            align-items: center;
            gap: 10px;
        }}

        .pros-cons-container li:last-child {{
            border-bottom: none;
        }}

        /* ========== Quick Tips Layout ========== */
        .quicktips-container {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 16px;
            height: 100%;
            align-content: center;
        }}

        .quicktip-card {{
            background: rgba(255,255,255,0.95);
            border-radius: 16px;
            padding: 20px;
            text-align: center;
            color: #1e293b;
            box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        }}

        .quicktip-icon {{
            font-size: 28px;
            margin-bottom: 8px;
        }}

        .quicktip-card h4 {{
            font-size: 16px;
            font-weight: 700;
            margin-bottom: 4px;
        }}

        .quicktip-card p {{
            font-size: 13px;
            color: #64748b;
        }}

        /* ========== Case Study Layout ========== */
        .case-container {{
            display: flex;
            flex-direction: column;
            gap: 16px;
            height: 100%;
        }}

        .case-header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 16px;
            padding: 20px 24px;
            display: flex;
            align-items: center;
            gap: 16px;
        }}

        .case-icon {{
            font-size: 36px;
        }}

        .case-header h3 {{
            font-size: 20px;
            color: white;
        }}

        .case-dialogue {{
            display: flex;
            flex-direction: column;
            gap: 10px;
            flex: 1;
        }}

        .dialogue-item {{
            background: rgba(255,255,255,0.95);
            border-radius: 12px;
            padding: 14px 20px;
            color: #1e293b;
        }}

        .dialogue-item.user {{
            border-left: 4px solid #3b82f6;
        }}

        .dialogue-item.ai {{
            border-left: 4px solid #10b981;
        }}

        .dialogue-item.follow {{
            border-left: 4px solid #f59e0b;
        }}

        .dialogue-role {{
            font-size: 12px;
            font-weight: 600;
            color: #64748b;
            margin-bottom: 4px;
        }}

        .dialogue-text {{
            font-size: 14px;
        }}

        .case-result {{
            background: #dcfce7;
            border-radius: 12px;
            padding: 14px 20px;
            display: flex;
            align-items: center;
            gap: 12px;
        }}

        .result-icon {{
            font-size: 24px;
        }}

        .case-result p {{
            font-size: 15px;
            color: #166534;
        }}

        /* ========== Summary Cards Layout ========== */
        .summary-container {{
            display: flex;
            flex-direction: column;
            gap: 16px;
            height: 100%;
            justify-content: center;
        }}

        .summary-grid {{
            display: grid;
            grid-template-columns: repeat(5, 1fr);
            gap: 12px;
        }}

        .summary-item {{
            background: linear-gradient(135deg, #f59e0b 0%, #f97316 100%);
            border-radius: 14px;
            padding: 16px;
            text-align: center;
            box-shadow: 0 8px 20px rgba(245,158,11,0.25);
        }}

        .summary-icon {{
            font-size: 24px;
            margin-bottom: 6px;
        }}

        .summary-item p {{
            font-size: 14px;
            color: white;
            font-weight: 500;
        }}

        /* ========== CTA Layout ========== */
        .slide.cta {{
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            text-align: center;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }}

        .cta-icon {{
            font-size: 80px;
            margin-bottom: 24px;
        }}

        .cta-message {{
            font-size: 48px;
            font-weight: 900;
            margin-bottom: 16px;
        }}

        .cta-subtext {{
            font-size: 22px;
            opacity: 0.9;
            margin-bottom: 20px;
        }}

        .cta-footer {{
            font-size: 16px;
            opacity: 0.7;
            position: absolute;
            bottom: 40px;
        }}

        /* ========== Hero Layout ========== */
        .hero-container {{
            display: flex;
            align-items: center;
            gap: 40px;
            height: 100%;
        }}

        .hero-icon-large {{
            font-size: 120px;
            flex-shrink: 0;
        }}

        .hero-content {{
            flex: 1;
        }}

        .hero-desc {{
            font-size: 22px;
            line-height: 1.6;
            margin-bottom: 24px;
            opacity: 0.95;
        }}

        .hero-points {{
            list-style: none;
        }}

        .hero-points li {{
            font-size: 18px;
            padding: 12px 0;
            border-bottom: 1px solid rgba(255,255,255,0.2);
            display: flex;
            align-items: center;
            gap: 12px;
        }}

        .hero-points li:last-child {{
            border-bottom: none;
        }}

        /* ========== Single Column ========== */
        .single-col-container {{
            display: flex;
            flex-direction: column;
            gap: 16px;
        }}

        .content-box {{
            background: rgba(255,255,255,0.95);
            border-radius: 16px;
            padding: 24px;
            color: #1e293b;
            box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        }}

        .content-box h4 {{
            font-size: 18px;
            font-weight: 700;
            margin-bottom: 8px;
            display: flex;
            align-items: center;
            gap: 10px;
        }}

        .content-box p {{
            font-size: 15px;
            color: #475569;
        }}
    </style>
</head>
<body>
    <div class="slide {layout}" id="{slide_id}">
        <div class="slide-deco"></div>
        {title_html}
        <div class="slide-content">
            {content_html}
        </div>
    </div>
</body>
</html>"""

    # ========== Layout Renderers ==========

    @staticmethod
    def _render_layout(layout: str, content: Dict[str, Any]) -> str:
        """Render layout content HTML"""
        renderers = {
            "cover": TemplateService._render_cover,
            "hero": TemplateService._render_hero,
            "cards": TemplateService._render_cards,
            "comparison": TemplateService._render_comparison,
            "callout": TemplateService._render_callout,
            "flowchart": TemplateService._render_flowchart,
            "before_after": TemplateService._render_before_after,
            "feature_highlight": TemplateService._render_feature,
            "table": TemplateService._render_table,
            "formula": TemplateService._render_formula,
            "tip_box": TemplateService._render_tip_box,
            "checklist": TemplateService._render_checklist,
            "pros_cons": TemplateService._render_pros_cons,
            "quick_tips": TemplateService._render_quick_tips,
            "case_study": TemplateService._render_case_study,
            "summary_cards": TemplateService._render_summary,
            "cta": TemplateService._render_cta,
            "single_column": TemplateService._render_single_column,
            "two_columns": TemplateService._render_two_columns,
            "three_columns": TemplateService._render_three_columns,
        }
        renderer = renderers.get(layout, TemplateService._render_cover)
        return renderer(content)

    @staticmethod
    def _render_cover(content: Dict[str, Any]) -> str:
        title = content.get("title", "教程视频")
        subtitle = content.get("subtitle", "")
        author = content.get("author", "")
        organization = content.get("organization", "")
        return f"""<div class="cover-icon icon-large">{get_icon('robot')}</div>
    <h1 class="cover-title">{title}</h1>
    <p class="cover-subtitle">{subtitle}</p>
    <div class="cover-footer">
        <p class="cover-author">作者：{author}</p>
        <p class="cover-org">{organization}</p>
    </div>"""

    @staticmethod
    def _render_hero(content: Dict[str, Any]) -> str:
        icon_name = content.get("icon", "ai").lower()
        description = content.get("description", "")
        points = content.get("points", [])

        points_html = ""
        for p in points:
            points_html += f"<li><span class='icon icon-small'>{get_icon('ok')}</span> {p}</li>"

        return f"""<div class="hero-container">
    <div class="hero-icon-large icon-large">{get_icon(icon_name)}</div>
    <div class="hero-content">
        <p class="hero-desc">{description}</p>
        <ul class="hero-points">{points_html}</ul>
    </div>
</div>"""

    @staticmethod
    def _render_cards(content: Dict[str, Any]) -> str:
        cards = content.get("cards", [])
        html = '<div class="cards-grid">'
        for card in cards:
            icon_name = card.get('icon', '').lower()
            html += f"""<div class="card">
        <div class="card-icon icon">{get_icon(icon_name)}</div>
        <h3>{card.get('title', '')}</h3>
        <p>{card.get('description', '')}</p>
    </div>"""
        html += '</div>'
        return html

    @staticmethod
    def _render_comparison(content: Dict[str, Any]) -> str:
        bad = content.get("bad", {})
        good = content.get("good", {})

        bad_icon = bad.get('icon', 'X').lower()
        good_icon = good.get('icon', 'OK').lower()

        return f"""<div class="comparison-grid">
    <div class="comparison-box bad">
        <div class="comparison-icon icon">{get_icon(bad_icon if bad_icon != 'x' else 'x')}</div>
        <h3>{bad.get('label', '错误做法')}</h3>
        <div class="comparison-example">"{bad.get('example', '')}"</div>
        <p class="comparison-result">{bad.get('result', '')}</p>
    </div>
    <div class="comparison-box good">
        <div class="comparison-icon icon">{get_icon(good_icon if good_icon != 'ok' else 'ok')}</div>
        <h3>{good.get('label', '正确做法')}</h3>
        <div class="comparison-example">"{good.get('example', '')}"</div>
        <p class="comparison-result">{good.get('result', '')}</p>
    </div>
</div>"""

    @staticmethod
    def _render_callout(content: Dict[str, Any]) -> str:
        quote = content.get("quote", "")
        icon_name = content.get("icon", "!").lower()
        subtext = content.get("subtext", "")
        examples = content.get("examples", [])

        examples_html = ""
        for ex in examples:
            examples_html += f'<div class="example-item">"{ex}"</div>'

        return f"""<div class="callout-container">
    <div class="callout-box">
        <div class="callout-icon icon-large">{get_icon('alert')}</div>
        <p class="callout-quote">"{quote}"</p>
        <p class="callout-subtext">{subtext}</p>
    </div>
    <div class="callout-examples">{examples_html}</div>
</div>"""

    @staticmethod
    def _render_flowchart(content: Dict[str, Any]) -> str:
        steps = content.get("steps", [])
        html = '<div class="flowchart-container">'

        for i, step in enumerate(steps, 1):
            html += f"""<div class="flow-step">
        <div class="step-number">{i}</div>
        <h4>{step.get('title', '')}</h4>
        <p>{step.get('description', '')}</p>
    </div>"""

        html += '</div>'
        return html

    @staticmethod
    def _render_before_after(content: Dict[str, Any]) -> str:
        before = content.get("before", {})
        after = content.get("after", {})
        tip = content.get("tip", "")

        return f"""<div class="before-after-container">
    <div class="ba-box before">
        <h3><span class="icon icon-small">{get_icon('alert')}</span> {before.get('label', '之前')}</h3>
        <p>{before.get('text', '')}</p>
        <p class="issue">{before.get('issue', '')}</p>
    </div>
    <div class="ba-arrow"><span class="icon icon">{get_icon('arrow')}</span></div>
    <div class="ba-box after">
        <h3><span class="icon icon-small">{get_icon('ok')}</span> {after.get('label', '追问后')}</h3>
        <p>{after.get('text', '')}</p>
        <p class="improvement">{after.get('improvement', '')}</p>
    </div>
</div>
<p style="text-align:center;margin-top:16px;font-size:15px;opacity:0.8;">{tip}</p>"""

    @staticmethod
    def _render_feature(content: Dict[str, Any]) -> str:
        icon_name = content.get("icon", "DOC").lower()
        steps = content.get("steps", [])

        steps_html = ""
        for step in steps:
            step_icon = step.get('icon', '').lower()
            steps_html += f"""<div class="feature-step">
        <div class="feature-step-icon icon">{get_icon(step_icon)}</div>
        <h4>{step.get('title', '')}</h4>
        <p>{step.get('description', '')}</p>
    </div>"""

        return f"""<div class="feature-container">
    <div class="feature-icon icon-large">{get_icon(icon_name)}</div>
    <div class="feature-steps">{steps_html}</div>
</div>"""

    @staticmethod
    def _render_table(content: Dict[str, Any]) -> str:
        headers = content.get("headers", [])
        rows = content.get("rows", [])

        headers_html = "".join([f"<th>{h}</th>" for h in headers])
        rows_html = ""
        for row in rows:
            rows_html += "<tr>" + "".join([f"<td>{c}</td>" for c in row]) + "</tr>"

        return f"""<div class="table-container">
    <table class="data-table">
        <thead><tr>{headers_html}</tr></thead>
        <tbody>{rows_html}</tbody>
    </table>
</div>"""

    @staticmethod
    def _render_formula(content: Dict[str, Any]) -> str:
        formula = content.get("formula", "")
        elements = content.get("elements", [])

        elements_html = ""
        for elem in elements:
            elem_icon = elem.get('icon', '').lower()
            elements_html += f"""<div class="formula-elem">
        <div class="elem-icon icon">{get_icon(elem_icon)}</div>
        <h4>{elem.get('name', '')}</h4>
        <p class="elem-example">"{elem.get('example', '')}"</p>
    </div>"""

        return f"""<div class="formula-container">
    <div class="formula-main">
        <p class="formula-text">{formula}</p>
    </div>
    <div class="formula-elements">{elements_html}</div>
</div>"""

    @staticmethod
    def _render_tip_box(content: Dict[str, Any]) -> str:
        tip = content.get("tip", "")
        benefits = content.get("benefits", [])
        when_to_use = content.get("when_to_use", "")

        benefits_html = ""
        for b in benefits:
            b_icon = b.get('icon', '').lower()
            benefits_html += f"""<div class="benefit-item">
        <span class="benefit-icon icon-small">{get_icon(b_icon)}</span>
        <span>{b.get('text', '')}</span>
    </div>"""

        return f"""<div class="tip-container">
    <div class="tip-header">
        <span class="tip-icon icon">{get_icon('search')}</span>
        <h3>{tip}</h3>
    </div>
    <div class="tip-benefits">{benefits_html}</div>
    <div class="tip-footer">{when_to_use}</div>
</div>"""

    @staticmethod
    def _render_checklist(content: Dict[str, Any]) -> str:
        icon_name = content.get("icon", "LIST").lower()
        items = content.get("items", [])

        items_html = ""
        for item in items:
            item_icon = item.get('icon', '').lower()
            items_html += f"""<div class="checklist-item">
        <div class="check-icon icon">{get_icon(item_icon)}</div>
        <h4>{item.get('title', '')}</h4>
        <p>{item.get('description', '')}</p>
    </div>"""

        return f"""<div class="checklist-container">
    <div class="checklist-icon icon-large">{get_icon(icon_name)}</div>
    <div class="checklist-items">{items_html}</div>
</div>"""

    @staticmethod
    def _render_pros_cons(content: Dict[str, Any]) -> str:
        pros = content.get("pros", {})
        cons = content.get("cons", {})

        pros_items = "".join([f"<li><span class='icon icon-small'>{get_icon('ok')}</span> {item}</li>" for item in pros.get('items', [])])
        cons_items = "".join([f"<li><span class='icon icon-small'>{get_icon('alert')}</span> {item}</li>" for item in cons.get('items', [])])

        return f"""<div class="pros-cons-container">
    <div class="pros-box">
        <div class="pros-cons-header">
            <span class="icon icon-small">{get_icon('ok')}</span>
            <h3>{pros.get('title', '优势')}</h3>
        </div>
        <ul>{pros_items}</ul>
    </div>
    <div class="cons-box">
        <div class="pros-cons-header">
            <span class="icon icon-small">{get_icon('alert')}</span>
            <h3>{cons.get('title', '注意事项')}</h3>
        </div>
        <ul>{cons_items}</ul>
    </div>
</div>"""

    @staticmethod
    def _render_quick_tips(content: Dict[str, Any]) -> str:
        tips = content.get("tips", [])
        html = '<div class="quicktips-container">'

        for tip in tips:
            tip_icon = tip.get('icon', '').lower()
            html += f"""<div class="quicktip-card">
        <div class="quicktip-icon icon">{get_icon(tip_icon)}</div>
        <h4>{tip.get('title', '')}</h4>
        <p>{tip.get('text', '')}</p>
    </div>"""

        html += '</div>'
        return html

    @staticmethod
    def _render_case_study(content: Dict[str, Any]) -> str:
        icon_name = content.get("icon", "CASE").lower()
        scenario = content.get("scenario", "")
        dialogue = content.get("dialogue", [])
        result = content.get("result", "")

        dialogue_html = ""
        for d in dialogue:
            role_class = "user" if d.get("role") == "用户" else "ai" if d.get("role") == "豆包" else "follow"
            dialogue_html += f"""<div class="dialogue-item {role_class}">
        <div class="dialogue-role">{d.get('role', '')}</div>
        <p class="dialogue-text">"{d.get('text', '')}"</p>
    </div>"""

        return f"""<div class="case-container">
    <div class="case-header">
        <span class="case-icon icon">{get_icon(icon_name)}</span>
        <h3>{scenario}</h3>
    </div>
    <div class="case-dialogue">{dialogue_html}</div>
    <div class="case-result">
        <span class="result-icon icon-small">{get_icon('star')}</span>
        <p>{result}</p>
    </div>
</div>"""

    @staticmethod
    def _render_summary(content: Dict[str, Any]) -> str:
        items = content.get("items", [])
        html = '<div class="summary-container"><div class="summary-grid">'

        for item in items:
            html += f"""<div class="summary-item">
        <div class="summary-icon">{item.get('icon', '')}</div>
        <p>{item.get('text', '')}</p>
    </div>"""

        html += '</div></div>'
        return html

    @staticmethod
    def _render_cta(content: Dict[str, Any]) -> str:
        message = content.get("message", "")
        subtext = content.get("subtext", "")
        footer = content.get("footer", "")

        return f"""<div class="cta-icon icon-large">{get_icon('arrow')}</div>
    <h1 class="cta-message">{message}</h1>
    <p class="cta-subtext">{subtext}</p>
    <p class="cta-footer">{footer}</p>"""

    @staticmethod
    def _render_single_column(content: Dict[str, Any]) -> str:
        items = content.get("items", [])
        html = '<div class="single-col-container">'

        for item in items:
            item_icon = item.get('icon', '').lower()
            html += f"""<div class="content-box">
        <h4><span class="icon icon-small">{get_icon(item_icon)}</span> {item.get('title', '')}</h4>
        <p>{item.get('description', '')}</p>
    </div>"""

        html += '</div>'
        return html

    @staticmethod
    def _render_two_columns(content: Dict[str, Any]) -> str:
        return TemplateService._render_single_column(content)

    @staticmethod
    def _render_three_columns(content: Dict[str, Any]) -> str:
        return TemplateService._render_single_column(content)
