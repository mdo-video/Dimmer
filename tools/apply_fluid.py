from pathlib import Path
import sys
import shutil

project = Path(sys.argv[1])
root = project / "app/src/main/java"
base = root / "com/mdovideo/dimmer"
def replace(s, old, new, expected=None):
    n = s.count(old)
    if n == 0 or (expected is not None and n != expected):
        raise SystemExit(f"Fluid anchor mismatch ({n}): {old[:100]}")
    return s.replace(old, new)

dest = root / "com/mdovideo/fluid/FluidEngine.kt"
dest.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(Path(__file__).resolve().parents[1] / "design-system/FluidEngine.kt", dest)
p = project / "app/build.gradle.kts"
s = p.read_text()
s = replace(s, '    implementation("androidx.compose.ui:ui")', '    implementation("androidx.compose.ui:ui")\n    implementation("androidx.compose.foundation:foundation")',1)
p.write_text(s)

p = base / "ScreenCards.kt"
s = p.read_text()
s = replace(s, "package com.mdovideo.dimmer\n", "package com.mdovideo.dimmer\n\nimport com.mdovideo.fluid.FluidEngine\nimport androidx.compose.foundation.layout.heightIn\nimport androidx.compose.ui.text.font.FontWeight\n",1)
s = replace(s, """    Card(
        shape = CardShape,
        colors = CardDefaults.cardColors(
            containerColor = if (enabled) cs.primaryContainer else cs.surfaceContainerHigh,
            contentColor = if (enabled) cs.onPrimaryContainer else cs.onSurface,
        ),
        modifier = Modifier.clip(CardShape).clickable { onToggle(!enabled) },
    ) {""", """    FluidEngine.Panel(Modifier.fillMaxWidth().clip(CardShape).clickable { onToggle(!enabled) },radius=24.dp,hero=true) {""",1)
s = replace(s, """            Surface(
                shape = CircleShape,
                color = if (enabled) cs.primary else cs.surfaceContainerHighest,
                contentColor = if (enabled) cs.onPrimary else cs.onSurfaceVariant,
            ) {
                Box(Modifier.size(48.dp), contentAlignment = Alignment.Center) { Icon(Icons.Filled.NightsStay, null) }
            }""", """            FluidEngine.Ring(if(enabled) 1f else 0f, Modifier.size(66.dp)) {
                Icon(Icons.Filled.NightsStay, null, tint=cs.primary, modifier=Modifier.size(28.dp))
            }""",1)
s = replace(s, 'Text("Oscuramento", style = MaterialTheme.typography.titleLarge)', 'Text("Oscuramento", style = MaterialTheme.typography.titleLarge, fontWeight=FontWeight.Bold)',1)
s = replace(s, 'Text(if (enabled) "Attivo" else "Spento", style = MaterialTheme.typography.bodyMedium)', 'Text(if (enabled) "Attivo" else "Spento", style = MaterialTheme.typography.bodyMedium, color=if(enabled) cs.primary else cs.onSurfaceVariant)',1)
s = replace(s, 'Card(shape = CardShape, colors = CardDefaults.cardColors(containerColor = cs.surfaceContainerHigh)) {', 'FluidEngine.Panel(Modifier.fillMaxWidth(),radius=20.dp) {')
s = replace(s, """    Card(
        shape = CardShape,
        colors = CardDefaults.cardColors(containerColor = cs.surfaceContainerHigh),
        modifier = Modifier.clip(CardShape).clickable { onChecked(!checked) },
    ) {""", """    FluidEngine.Panel(Modifier.fillMaxWidth().clip(CardShape).clickable { onChecked(!checked) },radius=20.dp) {""",1)
s = replace(s, 'Modifier.padding(20.dp)', 'Modifier.fillMaxWidth().padding(16.dp)')
s = s.replace('Modifier.fillMaxWidth().padding(20.dp)', 'Modifier.fillMaxWidth().padding(16.dp)')
# Preserve safety-related warnings, switches, permission cards, sliders and callback code.
p.write_text(s)
p = base / "MainActivity.kt"
s = p.read_text()
s = replace(s, "import androidx.compose.material3.LargeTopAppBar\n", "import androidx.compose.material3.TopAppBar\n",1)
s = replace(s, "TopAppBarDefaults.exitUntilCollapsedScrollBehavior()", "TopAppBarDefaults.pinnedScrollBehavior()",1)
s = replace(s, "LargeTopAppBar(", "TopAppBar(",1)
s = replace(s, "TopAppBarDefaults.largeTopAppBarColors(", "TopAppBarDefaults.topAppBarColors(",1)
s = replace(s, ".padding(horizontal = 16.dp, vertical = 8.dp)", ".padding(horizontal = 16.dp, vertical = 12.dp)",1)
p.write_text(s)
print("Fluid source and Dimmer visual layout updated")
