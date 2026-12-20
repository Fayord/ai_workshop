"""Notebook display helpers. The learner chooses the walls and fills each basin."""

from IPython.display import SVG, display


def show(heights, left=0, right=None, depths=None):
    """Draw one pair, or draw the learner's proposed rain depths above the bars."""
    if right is None:
        right = len(heights) - 1
    if not 0 <= left < right < len(heights):
        raise ValueError("Choose two different walls, left before right.")
    rain = depths is not None
    if rain and (len(depths) != len(heights) or any(d < 0 for d in depths)):
        raise ValueError("Give one nonnegative depth per bar.")
    level = min(heights[left], heights[right])
    area = (right - left) * level
    unit = 42
    base = 48 + max(heights) * unit
    width = 80 + len(heights) * unit
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{base+50}" '
        f'viewBox="0 0 {width} {base+50}" font-family="sans-serif" font-size="13">',
        '<rect width="100%" height="100%" rx="10" fill="#f4f7fa"/>',
    ]

    def block(x, y, w, h, color):
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>')

    def label(x, y, value):
        parts.append(f'<text x="{x}" y="{y}" text-anchor="middle" fill="#203149">{value}</text>')

    if not rain:
        block(40 + left*unit, base - level*unit, (right-left)*unit, level*unit, "#90d9f5")
    for i, h in enumerate(heights):
        x = 40 + i*unit
        top = base - h*unit
        if rain:
            if h + depths[i] > max(heights):
                raise ValueError("Water would run over the highest wall. Check your depths.")
            block(x-20, top, 40, h*unit, "#506177")
            block(x-20, top-depths[i]*unit, 40, depths[i]*unit, "#90d9f5")
            label(x, top-depths[i]*unit-8, depths[i])
        else:
            chosen = i in (left, right)
            block(x-3, top, 6, h*unit, "#673588" if chosen else "#99a7b5")
            label(x, top-8, h)
        label(x, base+20, i)
    block(17, base, len(heights)*unit+4, 2, "#203149")
    label(width//2, base+40, "Index")
    parts.append("</svg>")
    display(SVG("".join(parts)))
    if rain:
        print("Your proposed total =", sum(depths), "units. Check each depth against both sides.")
    else:
        print(f"Width {right-left} × limiting height {level} = {area} square units")
    return sum(depths) if rain else area


def explore(heights):
    """Move either end by selecting a new pair of indices."""
    try:
        import ipywidgets as widgets
    except ImportError:
        print("Use show(heights, left, right) to change the pair.")
        show(heights)
        return
    slider = widgets.IntRangeSlider(value=(0, len(heights)-1), min=0,
                                    max=len(heights)-1, description="Walls")
    output = widgets.Output()

    def refresh(change):
        left, right = slider.value
        with output:
            output.clear_output(wait=True)
            if left == right:
                print("Move the handles apart to choose two walls.")
            else:
                show(heights, left, right)

    slider.observe(refresh, names="value")
    display(slider, output)
    refresh(None)
