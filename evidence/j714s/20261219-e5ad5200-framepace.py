#!/usr/bin/env python3
"""Fullscreen GTK4 animation on one monitor; records presentation times of every frame.
usage: framepace.py CONNECTOR SECONDS LABEL OUT.json
"""
import sys, json, statistics, gi
gi.require_version("Gtk", "4.0")
gi.require_version("Gdk", "4.0")
from gi.repository import Gtk, Gdk, GLib

conn, secs, label, out = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4]
pres = []          # presentation times (us)
seen = set()
state = {"x": 0.0, "start": None, "counter": 0}


def draw(area, cr, w, h, *_):
    cr.set_source_rgb(0.1, 0.1, 0.12); cr.paint()
    x = state["x"] % (w + 200) - 200
    cr.set_source_rgb(0.9, 0.5, 0.1); cr.rectangle(x, 0, 200, h); cr.fill()
    cr.set_source_rgb(1, 1, 1); cr.move_to(40, 80); cr.set_font_size(40)
    left = max(0, secs - (state["counter"] / 1e6 if state["start"] else 0))
    cr.show_text(f"{label}: measuring, {left:4.1f} s left. Do not close.")


def tick(widget, clock):
    now = clock.get_frame_time()
    if state["start"] is None:
        state["start"] = now
    state["counter"] = now - state["start"]
    state["x"] += 12
    fc = clock.get_frame_counter()
    for back in range(1, 12):
        t = clock.get_timings(fc - back)
        if t and t.get_complete() and (fc - back) not in seen:
            seen.add(fc - back)
            p = t.get_presentation_time()
            if p:
                pres.append(p)
    widget.queue_draw()
    if state["counter"] > secs * 1e6:
        app.quit()
        return False
    return True


def activate(app):
    win = Gtk.ApplicationWindow(application=app, title="framepace")
    area = Gtk.DrawingArea(); area.set_draw_func(draw)
    win.set_child(area)
    mon = None
    mons = Gdk.Display.get_default().get_monitors()
    for i in range(mons.get_n_items()):
        m = mons.get_item(i)
        if m.get_connector() == conn:
            mon = m
    win.present()
    if mon:
        win.fullscreen_on_monitor(mon)
    else:
        win.fullscreen()
    area.add_tick_callback(tick)


app = Gtk.Application(application_id="local.framepace")
app.connect("activate", activate)
app.run([])

pres.sort()
iv = [(b - a) / 1000 for a, b in zip(pres, pres[1:]) if b > a]
res = {"label": label, "connector": conn, "frames": len(pres)}
if iv:
    s = sorted(iv)
    p50 = statistics.median(s)
    res.update(intervals=len(iv), hz=round(1000 / statistics.mean(iv), 2), p50=round(p50, 3),
               p99=round(s[int(len(s) * 0.99) - 1], 3), max=round(s[-1], 3),
               gaps_over_1_5p=sum(1 for v in iv if v > 1.5 * p50))
json.dump(res, open(out, "w"))
print(json.dumps(res))
