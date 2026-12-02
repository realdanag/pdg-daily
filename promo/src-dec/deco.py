from common import *
import os
IMG='file:///home/claude/posts/dec/img/'
def has(n): return os.path.exists(f'/home/claude/posts/dec/img/{n}')
def pattern(color,op):
    # outlined squares, circles and zigzags like the December flyer
    return f'''<svg class="a" style="inset:0;width:1080px;height:1350px;opacity:{op}" aria-hidden="true"><defs><pattern id="pt" width="180" height="150" patternUnits="userSpaceOnUse" patternTransform="rotate(-8)"><rect x="14" y="18" width="46" height="46" rx="6" fill="none" stroke="{color}" stroke-width="3"/><rect x="26" y="30" width="22" height="22" rx="3" fill="none" stroke="{color}" stroke-width="3"/><circle cx="118" cy="40" r="24" fill="none" stroke="{color}" stroke-width="3"/><path d="M20 112 l18 -18 l18 18 l18 -18 l18 18" fill="none" stroke="{color}" stroke-width="3" stroke-linejoin="round"/><circle cx="150" cy="118" r="10" fill="none" stroke="{color}" stroke-width="3"/></pattern></defs><rect width="100%" height="100%" fill="url(#pt)"/></svg>'''
def flake(x,y,s,color,op):
    return f'<svg class="a" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;opacity:{op}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M12 2v20M3.3 7l17.4 10M3.3 17L20.7 7M12 5l-2-2M12 5l2-2M12 19l-2 2M12 19l2 2"/></svg>'
def dot(s): return f'<span style="display:inline-block;width:{s}px;height:{s}px;border-radius:50%;background:{G};margin-left:8px"></span>'
def qmark(fs_dot_w,fs_dot_h,fill='#fff'):
    return f'<span style="position:relative;display:inline-block"><span style="color:{fill};display:inline-block;clip-path:inset(-10% -10% 25% -10%)">?</span><span style="position:absolute;left:50%;bottom:2px;width:{fs_dot_w}px;height:{fs_dot_h}px;margin-left:-{fs_dot_w//2+3}px;border-radius:50%;background:{G}"></span></span>'
def footer(dark):
    if dark: return f'''<div class="a" style="left:50%;transform:translateX(-50%);bottom:52px;display:flex;align-items:center;gap:14px;background:#fff;color:{RD1};font-weight:900;font-size:25px;border-radius:22px;padding:14px 24px;white-space:nowrap;box-shadow:0 12px 34px rgba(30,0,6,.4);z-index:9">{ic("PH",G,RD2)}+233 (0)50 332 0548<span style="width:1.5px;height:32px;background:rgba(178,14,38,.25)"></span>{ic("IG",RD1)}{ic("TT",RD1)}{ic("X",RD1)}<span style="font-weight:700;font-size:21px">@thedanagstudio</span></div>'''
    return f'''<div class="a" style="left:50%;transform:translateX(-50%);bottom:52px;display:flex;align-items:center;gap:14px;background:linear-gradient(135deg,{RD1},{RD2});color:#fff;font-weight:900;font-size:25px;border-radius:22px;padding:14px 24px;white-space:nowrap;box-shadow:0 12px 34px rgba(90,0,15,.3);z-index:9">{ic("PH",G,RD2)}+233 (0)50 332 0548<span style="width:1.5px;height:32px;background:rgba(255,255,255,.3)"></span>{ic("IG","rgba(255,255,255,.15)")}{ic("TT","rgba(255,255,255,.15)")}{ic("X","rgba(255,255,255,.15)")}<span style="font-weight:700;font-size:21px">@thedanagstudio</span></div>'''
def el(name,style):
    return f'<img class="a" src="{IMG}{name}" style="{style}">' if has(name) else ''
