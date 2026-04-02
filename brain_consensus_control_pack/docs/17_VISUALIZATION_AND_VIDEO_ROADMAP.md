# 17. VISUALIZATION AND VIDEO ROADMAP

## 1. Purpose

Visualization is a first-class workstream, not post-hoc polish.

The project should eventually support:
- clear scientific plots for reports
- network representations that make structure visible
- temporal visuals that show how connectivity evolves
- side-by-side cohort-difference videos
- highlighted regions or subnetworks of interest

## 2. Static deliverables to support early

### 2.1 Network snapshots
- representative connectivity graphs by band and/or time window
- consensus-reference snapshots
- cohort-average snapshots

### 2.2 Heatmaps
- subject deviation heatmaps
- cohort mean deviation heatmaps
- node importance heatmaps
- between-group difference heatmaps

### 2.3 Summary plots
- metric distributions by cohort
- within-group cluster plots
- feature salience plots

## 3. Dynamic deliverables to support later

### 3.1 Animated reconstruction
Show connectivity evolution over time windows.

### 3.2 Side-by-side cohort comparison
Compare:
- reference
- tinnitus
- deafness
- control

using consistent scales and synchronized frames.

### 3.3 Highlighted deviations
Use overlays to show:
- candidate regions
- strongest deviations
- evolving motifs

### 3.4 Optional 3D or source-space rotation
Only if coordinates or source reconstructions genuinely support it.

## 4. Data requirements for video support

To make later animation possible, preserve:
- time-window indexed outputs
- consistent node coordinates or region positions
- stable color scale conventions
- per-frame metadata
- annotation-ready difference scores

## 5. Frame-generation rules

If video work begins, every frame set should record:
- source data version
- frame generation config
- color mapping
- annotation layers
- cohort comparison structure

## 6. Scientific caution

Visual emphasis must not overstate certainty.
If a highlighted difference is based on proxy-level comparability or high uncertainty, the video or graphic should signal that.

## 7. Early implementation advice

Do not start with polished video.
Start with:
1. reproducible static figures
2. frame-ready data structures
3. proof-of-concept frame sequences
4. only then encoded videos
