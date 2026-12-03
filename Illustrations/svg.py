svg_content = '''<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 560" width="1000" height="560" font-family="DejaVu Sans, Arial, sans-serif">
  <!-- Background -->
  <rect width="1000" height="560" fill="#ffffff" />

  <!-- Arrowhead Markers -->
  <defs>
    <marker id="dim-arrow-end" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 1 1.5 L 8 5 L 1 8.5" fill="none" stroke="#111111" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" />
    </marker>
    <marker id="dim-arrow-start" viewBox="0 0 10 10" refX="2" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 9 1.5 L 2 5 L 9 8.5" fill="none" stroke="#111111" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" />
    </marker>
  </defs>

  <!-- Layer 1: Concentric Coils & Core -->
  <g id="concentric-coils">
    <!-- Primary Coil (Outer Circle) -->
    <circle cx="380" cy="200" r="170" fill="none" stroke="#111111" stroke-width="3" />
    <!-- Secondary Coil (Middle Circle) -->
    <circle cx="380" cy="200" r="115" fill="none" stroke="#111111" stroke-width="3" />
    <!-- Material of Interest (Inner Filled Circle) -->
    <circle cx="380" cy="200" r="38" fill="#080808" stroke="#080808" stroke-width="2" />
  </g>

  <!-- Layer 2: Primary Circuit (Left Side) -->
  <g id="primary-circuit" fill="none" stroke="#111111" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round">
    <!-- Top Wire from Primary Coil Top -->
    <polyline points="380,30 118,30 118,75" />
    
    <!-- Resistor Rp -->
    <rect x="100" y="75" width="36" height="68" fill="#ffffff" stroke="#111111" stroke-width="2.8" />
    
    <!-- Wire between Resistor and AC Source -->
    <line x1="118" y1="143" x2="118" y2="218" />
    
    <!-- AC Voltage Source Vx -->
    <circle cx="118" cy="240" r="22" fill="#ffffff" stroke="#111111" stroke-width="2.8" />
    <!-- Sine Wave inside AC Source -->
    <path d="M 106 240 C 110 230, 114 230, 118 240 C 122 250, 126 250, 130 240" stroke-width="2.4" />
    
    <!-- Bottom Wire to Primary Coil Bottom -->
    <polyline points="118,262 118,370 380,370" />
  </g>

  <!-- Layer 3: Centerline & Radius Projection Dashed Lines -->
  <g id="projection-lines" fill="none" stroke="#111111" stroke-width="2.2" stroke-dasharray="10,9" stroke-linecap="round">
    <!-- Vertical Centerline through Concentric Circles -->
    <line x1="380" y1="30" x2="380" y2="515" />
    
    <!-- Left Tangent Projection for Material Radius (rm) -->
    <line x1="342" y1="200" x2="342" y2="412" />
    
    <!-- Left Tangent Projection for Secondary Coil Radius (rs) -->
    <line x1="265" y1="200" x2="265" y2="445" />
    
    <!-- Left Tangent Projection for Primary Coil Radius (rp) -->
    <line x1="210" y1="200" x2="210" y2="500" />
  </g>

  <!-- Layer 4: Radius Dimension Arrows & Labels -->
  <g id="radius-dimensions">
    <!-- Radius rm -->
    <line x1="345" y1="395" x2="377" y2="395" stroke="#111111" stroke-width="2" marker-start="url(#dim-arrow-start)" marker-end="url(#dim-arrow-end)" />
    <text x="361" y="420" fill="#111111" font-size="22" font-style="italic" font-family="DejaVu Serif, Georgia, serif" text-anchor="middle">r<tspan dy="5" font-size="16">m</tspan></text>

    <!-- Radius rs -->
    <line x1="268" y1="435" x2="377" y2="435" stroke="#111111" stroke-width="2" marker-start="url(#dim-arrow-start)" marker-end="url(#dim-arrow-end)" />
    <text x="322" y="468" fill="#111111" font-size="24" font-style="italic" font-family="DejaVu Serif, Georgia, serif" text-anchor="middle">r<tspan dy="5" font-size="17">s</tspan></text>

    <!-- Radius rp -->
    <line x1="213" y1="490" x2="377" y2="490" stroke="#111111" stroke-width="2" marker-start="url(#dim-arrow-start)" marker-end="url(#dim-arrow-end)" />
    <text x="295" y="528" fill="#111111" font-size="25" font-style="italic" font-family="DejaVu Serif, Georgia, serif" text-anchor="middle">r<tspan dy="6" font-size="18">p</tspan></text>
  </g>

  <!-- Layer 5: Component & Callout Labels -->
  <g id="labels">
    <!-- Circuit Labels (Left) -->
    <text x="72" y="118" fill="#111111" font-size="26" font-style="italic" font-family="DejaVu Serif, Georgia, serif" text-anchor="middle">R<tspan dy="5" font-size="18">p</tspan></text>
    <text x="64" y="248" fill="#111111" font-size="26" font-style="italic" font-family="DejaVu Serif, Georgia, serif" text-anchor="middle">V<tspan dy="5" font-size="18">x</tspan></text>

    <!-- Callout Leader Lines (Right) -->
    <g fill="none" stroke="#111111" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
      <!-- Primary Coil Leader -->
      <line x1="518" y1="95" x2="585" y2="95" />
      <!-- Secondary Coil Leader -->
      <line x1="495" y1="200" x2="590" y2="200" />
      <!-- Material of Interest Leader -->
      <polyline points="408,225 515,328 600,328" />
    </g>

    <!-- Callout Text Labels (Right) -->
    <text x="605" y="103" fill="#111111" font-size="25" font-weight="bold">Primary Coil</text>
    <text x="608" y="208" fill="#111111" font-size="25" font-weight="bold">Secondary Coil</text>
    <text x="615" y="336" fill="#111111" font-size="25" font-weight="bold">Material of interest.</text>
  </g>
</svg>
'''

with open("concentric_coils_diagram.svg", "w", encoding="utf-8") as f:
    f.write(svg_content)

print("Saved concentric_coils_diagram.svg successfully.")
