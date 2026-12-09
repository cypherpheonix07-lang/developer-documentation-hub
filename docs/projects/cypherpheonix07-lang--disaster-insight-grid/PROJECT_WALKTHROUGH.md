# AegisVision AI (Disaster Insight Grid) — Complete Project Walkthrough & Technical Dossier

**Autonomous Multimodal Disaster Intelligence, Digital Twin Command Platform & Emergency Operations Center**

---

## 1. Executive Summary & Vision

**AegisVision AI** is an enterprise-grade, mission-critical emergency intelligence and digital twin command operating system. Built to replace fragmented, static dashboards, it delivers end-to-end situational awareness by fusing multimodal sensor data—orbital SAR/optical satellites, high-definition UAV drone flights, geo-tagged citizen field reports, and hydrological models—into a single actionable operational picture.

### Core Metaphor

> **"Palantir Foundry + Google Earth Digital Twin + AI Copilot + Emergency Command Center"**

Designed for:

- **National & Global Disaster Authorities**: NDMA India, FEMA Region 4, UN OCHA Rapid Response.
- **Humanitarian Organizations**: International Federation of Red Cross (IFRC), Copernicus Emergency Management Service.
- **Urban Infrastructure & Recovery Teams**: Municipal emergency squads, civil defense engineers, hospital logistics directors.

### Active Simulated Incident: Cyclone Vaayu

- **Location**: Chennai Metropolitan Coastal Basin, Tamil Nadu (Marina Coast, Adyar River Basin, Velachery, T. Nagar, Guindy).
- **Classification**: Category 4 Very Severe Cyclonic Storm (VSCS).
- **Conditions**: 165 km/h sustained wind gusts, 280 mm 24-hour precipitation, 3.1 m peak storm surge.
- **Active Surveyed Footprint**: 500+ building structures, 4 key medical hospitals, 10 primary transit arterial roads across 5 operational zones.

---

## 2. High-Level System Architecture

AegisVision AI operates on a reactive, dual-mode frontend architecture built on **React 19**, **TypeScript**, and **TanStack Start**:

```
                                    +-----------------------------------------------+
                                    |               AEGISVISION AI                  |
                                    |     Client / Server SSR (TanStack Start)      |
                                    +-----------------------------------------------+
                                                           |
                           +-------------------------------+-------------------------------+
                           |                                                               |
                 [ MODE 1: PUBLIC ]                                              [ MODE 2: TACTICAL ]
                 Landing Platform                                                Command Center Deck
                 (LandingWebsite.tsx)                                            (AegisVisionCommandCenter)
                           |                                                               |
            +--------------+--------------+                           +--------------------+--------------------+
            |                             |                           |                    |                    |
     Capability Grid              Agent Swarm DAG              Global Header       Tactical Modules    Floating Overlays
     - Multimodal Fusion         - 7 Stage Pipeline            - Live Telemetry    (10 Workspaces via  - AI Copilot
     - Digital Twin Preview      - Inter-Sensor Matrix         - Active Siren        Sidebar 1-0)      - Command Palette
     - Humanitarian Coalition    - Reliability Weights         - Clearance Switch                      - Detail Drawer
                                                                                                       - Override Modal
```

### Technology Stack Summary

| Layer                  | Technologies Used                                                              | Key Purpose                                                                    |
| ---------------------- | ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ |
| **Core Framework**     | React 19, TypeScript, TanStack Start, TanStack Router                          | File-based routing, server-side rendering (SSR), strict typing                 |
| **State Management**   | Zustand (9 decoupled micro-stores)                                             | Ultra-fast client state without context re-render thrashing                    |
| **3D Digital Twin**    | Three.js, React Three Fiber (`@react-three/fiber`), Drei (`@react-three/drei`) | Real-time WebGL rendering of procedural 3D buildings & animated flood waves    |
| **Styling & UI**       | Tailwind CSS v4, Radix UI Primitives, Lucide Icons, Glassmorphism              | Mission-critical dark aesthetic, tactical HUD layout, accessibility            |
| **Data Visualization** | Recharts, SVG Vector Canvas                                                    | Interactive 2D coordinate projections, damage distributions, confidence graphs |
| **Search & Command**   | `cmdk`                                                                         | Global keyboard-driven command palette (`Ctrl+K`)                              |
| **Build & Runtime**    | Vite 8, Nitro SSR Engine, Cloudflare compatibility                             | Fast HMR dev server and optimized production SSR bundle                        |

---

## 3. Dual-Mode Experience: Landing vs. Tactical Command

The application provides a seamless transition between two operational modes managed via `useUIStore.appMode`:

### Mode 1: Public Landing Platform (`LandingWebsite.tsx`)

A public-facing portal designed for international agencies, government executives, and media briefings:

1. **Interactive Hero Section**: Displays live telemetry of Cyclone Vaayu, casualty impact counters, and one-click CTA to launch the command center or inspect the 3D twin.
2. **Platform Capabilities Matrix**: Explains the 6 pillars: Multimodal AI Fusion, 3D Digital Twin, Multi-Agent Swarm, Predictive Hydrology, Explainable AI, and Resource Dispatch.
3. **Interactive 3D Digital Twin Preview**: Embeds a live WebGL viewport directly into the landing page.
4. **7-Stage Multi-Agent Workflow**: Illustrates how raw sensor feeds progress through Ingestion, Vision, Structural, Spatial, Routing, Dispatch, and Explainability nodes.
5. **Multi-Sensor Triangulation Case Study**: Visual demonstration of Sentinel-2 SAR (89% conf), UAV Drone Frame (96% conf), and Social Media posts (78% conf).
6. **Coalition Trust Bar**: Credibility endorsements from NDMA, FEMA, UN OCHA, IFRC, and Copernicus EMS.

### Mode 2: Tactical Command Center Deck (`index.tsx`)

The operational cockpit used by emergency commanders and tactical operators during live response:

- **Global Telemetry Header (`Header.tsx`)**
- **10 Tactical Module Workspaces (`Sidebar.tsx`)**
- **Collapsible Intelligence & Explainability Drawer (`BuildingDetailDrawer.tsx`)**
- **Contextual AI Copilot Drawer (`DisasterCopilot.tsx`)**
- **Instant Command Palette (`CommandPalette.tsx`)**

---

## 4. Deep Dive: 10 Tactical Modules & Key Workspaces

The sidebar allows instantaneous switching across 10 specialized workspaces, accessible via keyboard shortcuts `1` through `0`:

```
 [1] Command Center      [2] Geospatial Map      [3] 3D Digital Twin      [4] AI Vision Workspace
 [5] AI Evidence Engine  [6] Multi-Agent Ops     [7] Predictive Forecast  [8] Event Timeline
 [9] Resource Dispatch   [0] Analytics & Briefs
```

---

### Module 1: Tactical Command Overview (`CommandOverview.tsx`) — Shortcut: `1`

- **Purpose**: Provides an executive situational snapshot at a glance.
- **Key Features**:
  - **Top KPI Summary Strip**:
    - Surveyed Structures: **500+** (+142 since last satellite pass).
    - Critical Destroyed Structures: **135** (27% of compromised zone).
    - Population at Risk: **45,000** (Wave 1 evacuation ongoing).
    - Critical Infrastructure Risk: **4 Hospitals & 12 Power Substations Monitored**.
  - **Interactive Mini-Map & Zone Breakdown**: Real-time damage indices across Marina Coast, Adyar Basin, Velachery, T. Nagar, and Guindy.
  - **Recent Critical Alerts**: Instant access to live warnings (e.g., Adyar Bridge structural debris, Apollo Hospital power contingency).
  - **Quick Dispatch Actions**: One-click routing to team allocation.

---

### Module 2: Geospatial 2D Disaster Map (`DisasterMap2D.tsx`) — Shortcut: `2`

- **Purpose**: Full-scale GIS spatial awareness engine.
- **Key Features**:
  - **Mathematical Coordinate Projection**: Converts world space `[-120, 120] × [-100, 100]` into SVG canvas coordinates with pan-and-zoom matrix transformations.
  - **Damage-Coded Building Polygons**:
    - 🔴 **Destroyed** (`#e74c3c`): Structural failure / roof collapse.
    - 🟠 **Major Damage** (`#e67e22`): Severe façade deformation / inundation.
    - 🟡 **Minor Damage** (`#f39c12`): Partial wind damage / perimeter debris.
    - 🟢 **Safe / Intact** (`#2ecc71`): Structural integrity confirmed.
  - **GIS Layer Toggles**:
    - Flood Inundation contours with dynamic water depth rendering.
    - Road Status Overlays: Green (Open), Amber (Degraded), Red (Blocked).
    - Hospital Markers: Bed occupancy, road access, and power risk badges.
    - Fire spread hazard envelopes.
  - **Interactive Selection & Hover Dossier**: Clicking any structure opens the Right Intelligence Drawer and centers the viewport.

---

### Module 3: 3D WebGL Digital Twin (`DigitalTwinView.tsx`) — Shortcut: `3`

- **Purpose**: Immersive 3D structural and topological simulation built with Three.js and React Three Fiber.
- **Key Features**:
  - **Procedural City Footprints**: Renders hundreds of 3D building meshes with accurate heights, widths, and damage shaders.
  - **Dynamic Animated Flood Plane**:
    - Custom GLSL-driven sinusoidal wave animation (`Math.sin(clock * 1.5) * 0.12`).
    - Real-time elevation scrubber (+0.0 m to +3.0 m). As the operator raises the water height, low-lying coastal and basin structures become physically submerged.
  - **Camera Presets**: Isometric Commander View, Top-Down Aerial View, Coastal Shoreline Angle, and Close-Up Tactical Orbit.
  - **Before / After Baseline Mode**: Side-by-side or toggleable comparison between pre-disaster baseline state (all structures intact) and active cyclone impact.
  - **Bi-directional Highlighting**: Selecting a building illuminates its mesh with a high-intensity cyan emissive outline and synchronizes the UI state.

---

### Module 4: Multimodal AI Vision Workspace (`AIAnalysisWorkspace.tsx`) — Shortcut: `4`

- **Purpose**: AI model inference studio for inspecting raw satellite, drone, and social media feeds.
- **Key Features**:
  - **Preset Case Studies**:
    - `BLD-203`: Adyar Industrial Complex (4K UAV Oblique, Sortie D-07, 2.1 cm/px).
    - `BLD-118`: Velachery Central Sector (Sentinel-2 Multispectral SAR).
    - `BLD-045`: Marina Coastal School (Geo-Clustered Citizen Smartphone Imagery).
  - **Interactive Bounding Box Overlays (`bbox`)**: Visual detection rectangles highlighting Façade Shear Collapse, Debris Incursions, and Roof Truss Buckling.
  - **Explainability Feature Attribution**:
    - Roof Loss: 78%
    - Wall Deformation: 94%
    - Water Inundation: 1.8 m
    - Debris Radius: 14 m
  - **Simulated Inference Pipeline**: Live scanning animation passing through Preprocessing, Feature Extraction, Classification, and Provenance Logging.
  - **One-Click Adjudication**: Operator can verify verdicts and write to the audit trail.

---

### Module 5: AI Evidence Reasoning & Provenance Center (`EvidenceIntelligenceCenter.tsx`) — Shortcut: `5`

- **Purpose**: Explainable AI engine resolving conflicting multi-sensor reports.
- **Key Features**:
  - **Inter-Sensor Conflict Matrix**: Detects discrepancies between sensors (e.g., satellite passes indicating minor water contact while UAV imagery reveals complete internal collapse).
  - **Triangulated Evidence Weights**:
    - Sensor Reliability Weighting (UAV 96% vs. Satellite 89% vs. Social Media 78%).
    - Epistemic Certainty vs. Aleatoric Uncertainty quantification.
  - **Chronological Evidence Timeline**: Full audit trail of timestamps, algorithms, and confidence ratings for every observation.
  - **Human-in-the-Loop Adjudication**: Allows commanders to accept, override, or request active drone re-sensing.

---

### Module 6: Autonomous Multi-Agent Operations (`MultiAgentDashboard.tsx`) — Shortcut: `6`

- **Purpose**: Live operations console for the 7 coordinated AI sub-agents.
- **The 7 Autonomous Agents**:
  1. **Supervisor Agent**: Top-level DAG orchestrator and consensus arbiter.
  2. **Satellite Intelligence Agent**: Ingests Sentinel-2 SAR passes, computes NDWI (water index) and SAR backscatter deltas.
  3. **Drone Tactical Agent**: Coordinates autonomous UAV sorties (Sortie D-07 through D-10), optimizes flight paths based on information gain.
  4. **Social Media Verification Agent**: Filters noise, verifies geo-coordinates, deduplicates images, and matches timestamps.
  5. **Damage Assessment Classifier**: Computes building-level damage state probabilities.
  6. **Predictive Hydrology Agent**: Runs hydraulic flow models calculating inundation depth at T+1h, T+6h, T+24h.
  7. **Resource Optimization Agent**: Computes optimal resource allocations for ambulances, boats, and rescue teams.
- **Capabilities**: Inspect task queues, throughput sparklines, active findings, and accept/reject agent recommendations.

---

### Module 7: Predictive Hydrological & Casualty Forecast (`SimulationPanel.tsx`) — Shortcut: `7`

- **Purpose**: What-If temporal progression engine simulating disaster evolution over 24 hours.
- **Key Features**:
  - **Temporal Scrubber**:
    - **T+0h (Now)**: Current observed baseline.
    - **T+1h**: Short-term surge arrival (+0.8 m coastal water rise).
    - **T+6h**: Peak landfall surge (+2.3 m inundation, critical bridge submergence).
    - **T+24h**: Secondary riverine flooding and receding debris blockage.
  - **Flood Surge Delta Slider**: Manually adjust additional surge levels from +0.0 m to +3.0 m.
  - **Dynamic Casualty & Infrastructure Impact Calculation**:
    - Population at risk recalculation based on elevation models.
    - Hospital power failure and road isolation alerts.
    - Unsafe road corridor identification (e.g., Adyar Bridge Link, ECR Road).
  - **Phased Evacuation Wave Generator**: Generates safe routes and assigned high-ground shelters.

---

### Module 8: Disaster Event Timeline (`DisasterTimeline.tsx`) — Shortcut: `8`

- **Purpose**: Chronological master record of all meteorological, analytical, structural, and dispatch milestones.
- **Key Features**:
  - Filterable categories: Meteorological, AI Analysis, Structural Failure, and Tactical Dispatch.
  - Event cards with relative timestamps (`T-16h`, `T+0h`, `T+1.5h`, `T+3h`).
  - Jump-to-Action buttons: Clicking an event opens the relevant map sector, 3D twin coordinate, or dispatch record.

---

### Module 9: Emergency Resource Allocation & Fleet Dispatch (`ResourceDispatchPanel.tsx`) — Shortcut: `9`

- **Purpose**: Command hub for emergency response logistics and civil defense units.
- **Key Features**:
  - **Real-Time Resource Inventory**:
    - 10 Multi-Disciplinary Rescue Teams
    - 5 Advanced Life Support Ambulances
    - 8 High-Water Rescue Boats
    - 24 Emergency Trauma Medics
  - **Sector Allocation Cards**: Tracks assigned units across Adyar, Marina, Velachery, and T. Nagar.
  - **Live Dispatch Status Tracker**: Dispatched → En Route → On Scene → Completed.
  - **New Dispatch Modal (`NewDispatchModal.tsx`)**: Form to deploy specialized units with priority classification (Critical, High, Moderate) and target coordinates.

---

### Module 10: Analytics & Intelligence Briefing Center (`AnalyticsView.tsx`) — Shortcut: `0`

- **Purpose**: Statistical reporting, data exports, and command briefs.
- **Key Features**:
  - **Recharts Visualizations**:
    - Damage Distribution Donut Chart (Destroyed vs. Major vs. Minor vs. Intact).
    - Model Confidence Histogram (50% to 100% certainty spread).
  - **Export Data Products**:
    - One-click CSV export: `AegisVision-Buildings-[DATE].csv`.
    - One-click JSON intelligence dossier: Full telemetry, damage counts, and building arrays.
  - **Print Incident Brief (`PrintReportModal.tsx`)**: High-contrast, clean printable PDF layout formatted for emergency cabinet briefings and field commanders.

---

## 5. Reusable Tactical Components & Global Overlays

```
+---------------------------------------------------------------------------------------+
|                                    GLOBAL OVERLAYS                                    |
+---------------------------------------------------------------------------------------+
|  1. Detail Drawer (BuildingDetailDrawer.tsx)  | 4. Operator Override (OperatorOverrideModal.tsx) |
|  2. AI Copilot (DisasterCopilot.tsx)          | 5. New Dispatch Modal (NewDispatchModal.tsx)     |
|  3. Command Palette (CommandPalette.tsx)      | 6. Auth & Clearance Enclave (AuthModal.tsx)      |
+---------------------------------------------------------------------------------------+
```

### 1. Right Intelligence Drawer (`BuildingDetailDrawer.tsx`)

- Appears smoothly when any structure is selected on the 2D Map, 3D Twin, or Overview.
- **Before / After Comparison Slider**: Interactive 0-100% split viewer showing pre-event satellite baseline against post-event imagery.
- **Modal Sensor Tabs**: Switch between Sentinel-2 SAR, UAV Drone 4K frames, and Citizen crowdsourced reports.
- **Structural Attributes**: Elevation above sea level, building occupancy, structural classification, and damage verdict.
- **Actions**: One-click "Deploy Rescue Team", "Inspect in 3D Twin", or "Override Verdict".

### 2. Human-in-the-Loop Operator Override (`OperatorOverrideModal.tsx`)

- Essential for military, civil defense, and insurance governance.
- Allows operators with appropriate clearance to override an automated AI classification (e.g., from _Major_ to _Destroyed_).
- Requires mandatory selection of justification (e.g., "Ground responder confirmed foundation shear") and logs the operator ID, old verdict, new verdict, and timestamp into an immutable audit trail.

### 3. Disaster AI Copilot Drawer (`DisasterCopilot.tsx`)

- Persistent, context-aware conversational AI assistant accessible via the header toggle or quick shortcut.
- Pre-loaded with tactical query chips:
  - _"Which hospitals are at imminent power risk?"_
  - _"Simulate +2.0m storm surge in Adyar Basin"_
  - _"Show me all blocked arterial roads"_
  - _"Explain why BLD-203 was classified as Destroyed"_
- Returns structured action cards that execute directly in the app (e.g., automatically adjusting the simulation slider or flying the camera to a building).

### 4. Global Command Palette (`CommandPalette.tsx`)

- Triggered instantly with `Ctrl + K` or `Cmd + K`.
- Omni-search indexing every building ID, hospital name, road artery, and zone name.
- Selecting a search result smoothly flies the camera to the target location and opens its intelligence dossier.

### 5. Multi-Tenant Clearance & Security Enclave (`AuthModal.tsx`)

- Role-based access control supporting 4 international emergency organizations:
  - **NDMA India** (National Disaster Management Authority)
  - **FEMA Region 4** (Federal Emergency Management Agency)
  - **UN OCHA** (United Nations Office for the Coordination of Humanitarian Affairs)
  - **IFRC** (International Red Cross & Red Crescent)
- Clearance Levels from **Level 1 (Field Observer)** to **Level 4 (Supreme Ops Commander)**.

---

## 6. State Management Architecture

The platform uses 9 decoupled Zustand stores located in `src/stores/`, ensuring high-performance reactive updates across WebGL 3D, SVG 2D, and UI overlays:

```
src/stores/
├── useUIStore.ts           # Active tab, app mode (landing/app), drawer & modal visibility
├── useBuildingStore.ts     # Building collection, active selection, operator overrides dictionary
├── useIncidentStore.ts     # Meteorological telemetry, active alerts, hospitals, roads, audio siren
├── useAgentStore.ts        # 7 AI agents state, task queues, throughput, evidence cases & conflicts
├── useSimulationStore.ts   # Temporal step (T+0..24h), surge meters (+0..3m), dynamic impact metrics
├── useDispatchStore.ts     # Fleet inventory (teams, boats, ambulances), active dispatch lifecycle
├── useCopilotStore.ts      # Conversational message history, thinking state, interactive action cards
├── useAuthStore.ts         # User identity, organization profile, security clearance level
└── useMapStore.ts          # Pan coordinates, zoom level, layer visibility toggles, camera flyTo
```

---

## 7. Data Models & Domain Schema

The core domain schema resides in `src/data/incident.ts`. Key data interfaces:

```typescript
// Damage states conforming to international civil protection standards
export type DamageState = "intact" | "minor" | "major" | "destroyed";
export type Severity = "critical" | "high" | "moderate" | "low";
export type TimeStep = 0 | 1 | 6 | 24;

export interface Building {
  id: string;
  zoneId: string;
  x: number;
  z: number;
  w: number;
  d: number;
  h: number;
  type: "residential" | "commercial" | "hospital" | "school" | "industrial" | "shelter";
  occupancy: number;
  damage: DamageState;
  confidence: number;
  elevation: number;
}

export interface Hospital {
  id: string;
  buildingId: string;
  name: string;
  zoneId: string;
  beds: number;
  occupancyPct: number;
  powerFailureProb: number;
  roadAccess: "open" | "degraded" | "blocked";
  risk: Severity;
  reasons: string[];
}

export interface Road {
  id: string;
  name: string;
  points: [number, number][];
  status: "open" | "degraded" | "blocked";
  closureAt: TimeStep | null;
}

export interface EvidenceSource {
  source: "satellite" | "drone" | "social" | "sensor";
  label: string;
  observation: string;
  confidence: number;
  reliability: number;
  timestamp: string;
  agrees: boolean;
}
```

---

## 8. Verification, Build & Execution Guide

### How to Run Locally

1. **Verify Environment**:

   ```bash
   node -v  # Recommended: Node.js v20+ or v24+
   npm -v   # Recommended: npm v10+ or v12+
   ```

2. **Install Dependencies** (if needed):

   ```bash
   npm install --legacy-peer-deps
   ```

3. **Start the Development Server**:

   ```bash
   npm run dev
   ```
   - The dev server will automatically boot via Vite on `http://localhost:8080/` (or `http://localhost:8081/` if port 8080 is occupied).

4. **Production Build & Verification**:

   ```bash
   npm run build
   ```
   - Compiles client bundles and Cloudflare Nitro SSR server entry with zero errors.

5. **Linting & Code Formatting**:
   ```bash
   npm run lint
   npm run format
   ```

---

## 9. Keyboard Shortcuts & Operational Cheatsheet

| Key / Shortcut         | Action                                                               |
| ---------------------- | -------------------------------------------------------------------- |
| `1`                    | Switch to **Command Overview**                                       |
| `2`                    | Switch to **Geospatial 2D Map**                                      |
| `3`                    | Switch to **3D Digital Twin**                                        |
| `4`                    | Switch to **AI Vision Workspace**                                    |
| `5`                    | Switch to **AI Evidence Reasoning Engine**                           |
| `6`                    | Switch to **Multi-Agent Operations**                                 |
| `7`                    | Switch to **Predictive Forecast & Simulation**                       |
| `8`                    | Switch to **Disaster Event Timeline**                                |
| `9`                    | Switch to **Resource Dispatch & Fleet Command**                      |
| `0`                    | Switch to **Analytics & Intelligence Dossier**                       |
| `Ctrl + K` / `Cmd + K` | Open **Global Command Palette** (search buildings, hospitals, roads) |
| `Esc`                  | Close open drawers and modals                                        |

---

## 10. Future Extensibility & Enterprise Roadmap

1. **Live Ingestion Gateways**:
   - Direct hook into Copernicus Open Access Hub & Sentinel-2 L2A API for automated imagery ingestion upon orbital pass completion.
   - DJI FlightHub 2 / DroneLink SDK integration for automated UAV waypoint sortie execution.
2. **Geospatial Vector Tiles**:
   - Option to stream Mapbox GL or MapLibre vector tiles and Cesium 3D Photogrammetry Tiles for real-world global city meshes.
3. **Edge & Air-Gapped Deployment**:
   - Offline-first local SQLite / IndexedDB sync for mobile tactical command vehicles operating in severed network environments.
4. **Autonomous Voice Dispatch**:
   - WebRTC audio integration allowing field responders to verbally request structural dossiers and report on-scene updates directly to the AI Copilot.

---

_Dossier prepared and verified for AegisVision AI Operations._
