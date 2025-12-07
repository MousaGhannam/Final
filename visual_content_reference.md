# Visual Content Reference Document
## Ghannam_Mousa_Midterm.pptx - Riverbend Family Clinic QI Initiative

---

# VISUAL DESIGN ELEMENTS

## Color Scheme
- **Primary Header Color:** Steel blue/slate blue (#5B7C99 approximate)
- **Accent Color:** Rust/terracotta orange (#B86B4C approximate)
- **Text on Headers:** White
- **Body Text:** Black
- **Chart Lines:** Brown/rust color matching accent
- **Control Limits (UCL/LCL):** Blue dashed lines
- **Average/Centerline:** Blue solid line (darker)

## Slide Layout Pattern
- Header banner spans full width with diagonal orange accent in top-right corner
- White body area below header
- UTHealth Houston and McWilliams School of Biomedical Informatics branding on title slide
- Consistent header height across all slides (~15% of slide)

## Typography
- **Headers:** Sans-serif, bold, white text on blue background
- **Body Text:** Sans-serif (appears to be Calibri or similar)
- **Emphasis:** Bold for key terms and metrics

---

# CONTROL CHARTS

## SLIDE 5 - Current Challenges at Riverbend (4 Charts)

### Chart 1: Monthly Average Wait Time
| Attribute | Value |
|-----------|-------|
| **Title** | Monthly Average Wait Time |
| **X-Axis** | Month (1-12) |
| **Y-Axis** | Average Wait Time (minutes), Range: 5-40 |
| **UCL** | ~36-37 minutes (blue dashed line) |
| **LCL** | ~7-8 minutes (blue dashed line) |
| **Average/Centerline** | ~21-22 minutes (blue solid line) |

**Data Points (Estimated from Visual):**
| Month | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|-------|---|---|---|---|---|---|---|---|---|----|----|-----|
| Value | 18 | 15 | 12 | 17 | 20 | 28 | 25 | 22 | 27 | 25 | 28 | 26 |

**Pattern Analysis:**
- Clear upward trend starting at Month 5-6 (merger period)
- Pre-merger average: ~15-17 minutes
- Post-merger average: ~25-28 minutes
- No points exceed UCL (system in control but shifted)
- Target of ≤15 minutes NOT being met post-merger

---

### Chart 2: % Calls Returned Same Day
| Attribute | Value |
|-----------|-------|
| **Title** | % Calls Returned Same Day |
| **X-Axis** | Month (1-12) |
| **Y-Axis** | Percentage, Range: 65-100% |
| **UCL** | ~95% (blue dashed line) |
| **LCL** | ~70% (blue dashed line) |
| **Average/Centerline** | ~82-83% (blue solid line, labeled "Average") |

**Data Points (Estimated from Visual):**
| Month | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|-------|---|---|---|---|---|---|---|---|---|----|----|-----|
| Value | 78 | 85 | 87 | 85 | 83 | 78 | 82 | 88 | 80 | 82 | 85 | 80 |

**Pattern Analysis:**
- Fluctuating around 80-85% range
- Target of ≥95% NOT being met (target equals UCL)
- No clear trend - common cause variation
- Dip at Month 6 (merger period)

---

### Chart 3: % Results Communicated in 48h
| Attribute | Value |
|-----------|-------|
| **Title** | % Results Communicated in 48h |
| **X-Axis** | Month (1-12) |
| **Y-Axis** | Percentage, Range: 72-102% |
| **UCL** | ~97-98% (blue dashed line) |
| **LCL** | ~77-78% (blue dashed line) |
| **Average/Centerline** | ~87-88% (blue solid line) |

**Data Points (Estimated from Visual):**
| Month | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|-------|---|---|---|---|---|---|---|---|---|----|----|-----|
| Value | 90 | 88 | 87 | 90 | 88 | 82 | 95 | 85 | 90 | 87 | 82 | 85 |

**Pattern Analysis:**
- Target of ≥97% NOT being met
- Average at 88.1% per slide 7
- Notable dip at Month 6 and Month 11
- Spike at Month 7 (above average)
- System in control but below target

---

### Chart 4: Patient Satisfaction (%)
| Attribute | Value |
|-----------|-------|
| **Title** | Patient Satisfaction (%) |
| **X-Axis** | Month (1-12) |
| **Y-Axis** | Percentage, Range: 65-100% |
| **UCL** | ~94-95% (blue dashed line) |
| **LCL** | ~68-70% (blue dashed line) |
| **Average/Centerline** | ~82-83% (blue solid line) |

**Data Points (Estimated from Visual):**
| Month | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|-------|---|---|---|---|---|---|---|---|---|----|----|-----|
| Value | 88 | 85 | 82 | 85 | 82 | 78 | 82 | 85 | 80 | 78 | 80 | 78 |

**Pattern Analysis:**
- Declining trend visible
- Pre-merger: ~85-88%
- Post-merger: ~78-82%
- Consistent downward drift after Month 5

---

## SLIDE 6 - Current Challenges at Riverbend (3 Charts - Staff Metrics)

### Chart 1: % Confidence in Leadership
| Attribute | Value |
|-----------|-------|
| **Title** | % Confidence in Leadership |
| **X-Axis** | Month (1-12) |
| **Y-Axis** | Percentage, Range: 50-90% |
| **UCL** | ~83-85% (blue dashed line) |
| **LCL** | ~55-57% (blue dashed line) |
| **Average/Centerline** | ~70-72% (blue solid line) |

**Data Points (Estimated from Visual):**
| Month | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|-------|---|---|---|---|---|---|---|---|---|----|----|-----|
| Value | 72 | 68 | 65 | 70 | 62 | 58 | 68 | 75 | 78 | 80 | 75 | 80 |

**Pattern Analysis:**
- Sharp decline from Month 1-6 (merger uncertainty)
- Recovery trend from Month 7-12
- Lowest point at Month 6 (~58%)
- V-shaped recovery pattern
- High volatility during transition period

---

### Chart 2: % Staff Feeling Rushed
| Attribute | Value |
|-----------|-------|
| **Title** | % Staff Feeling Rushed |
| **X-Axis** | Month (M1-M12) |
| **Y-Axis** | Percentage, Range: 15-60% |
| **UCL** | ~55-57% (blue dashed line) |
| **LCL** | ~18-20% (blue dashed line) |
| **Average/Centerline** | ~37-38% (blue solid line) |

**Data Points (Estimated from Visual):**
| Month | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 | M11 | M12 |
|-------|----|----|----|----|----|----|----|----|----|----|-----|-----|
| Value | 30 | 32 | 35 | 35 | 38 | 45 | 42 | 48 | 45 | 50 | 48 | 52 |

**Pattern Analysis:**
- Clear UPWARD trend (worsening)
- Pre-merger: ~30-35%
- Post-merger: ~45-52%
- Steady increase after Month 5
- Nearly reaches UCL by Month 12
- Indicates increasing staff burden

---

### Chart 3: % Reporting Good Communication
| Attribute | Value |
|-----------|-------|
| **Title** | % Reporting Good Communication |
| **X-Axis** | Month (M1-M12) |
| **Y-Axis** | Percentage, Range: 60-90% |
| **UCL** | ~85-87% (blue dashed line) |
| **LCL** | ~62-63% (blue dashed line) |
| **Average/Centerline** | ~75% (blue solid line) |

**Data Points (Estimated from Visual):**
| Month | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 | M11 | M12 |
|-------|----|----|----|----|----|----|----|----|----|----|-----|-----|
| Value | 80 | 78 | 75 | 78 | 75 | 72 | 78 | 75 | 73 | 75 | 72 | 75 |

**Pattern Analysis:**
- Slight downward trend
- Fluctuating around 73-78% post-merger
- Pre-merger slightly higher (~78-80%)
- Relatively stable but below optimal

---

## SLIDE 7 - Control Chart Analysis (3 Charts with Key Metrics)

### Key Metrics Summary (Listed on Slide):
- **Wait time UCL:** 36.9 minutes
- **Same day call return:** 82.9% (average)
- **% Test results communicated in 48 hours:** 88.1%

### Interpretation Box:
> **What This Means:**
> - System is within statistical control
> - Common cause variation – fundamental change required to reduce variation

### Chart 1: Average Wait Time
| Attribute | Value |
|-----------|-------|
| **Title** | Average Wait Time |
| **X-Axis** | Month (1-12) |
| **Y-Axis** | Average Wait Time, Range: 5-40 |
| **UCL** | 36.9 minutes (confirmed in text) |
| **LCL** | ~7 minutes |

---

### Chart 2: % Calls Returned Same Day
| Attribute | Value |
|-----------|-------|
| **Title** | % Calls Returned Same Day |
| **Average** | 82.9% (confirmed in text) |
| **LCL** | ~68-70% |

---

### Chart 3: % Results Communicated in 48h
| Attribute | Value |
|-----------|-------|
| **Title** | % Results Communicated in 48h |
| **Average** | 88.1% (confirmed in text) |
| **LCL** | ~75% |

---

# FLOWCHARTS

## SLIDE 8 - Flowchart: Patient Calls

### Visual Elements
- **Shape Colors:**
  - Start/End nodes: Light green with green border (oval/rounded)
  - Process boxes: Light blue/white with black border (rectangle)
  - Decision diamonds: Cream/beige with black border
  - Problem area boxes: Peach/salmon color (indicating issues)

### Complete Process Flow

```
START: Patient calls clinic (green oval, left side)
         ↓
PROCESS: Front desk answers call (light blue box)
         ↓
DECISION: Is the call administrative or clinical? (beige diamond)
         ↓                              ↓
    [Administrative]              [Clinical]
         ↓                              ↓
PROCESS: Front desk              PROCESS: Forward to MA/Nurse triage
resolves issue                          ↓
(light blue box)                 PROCESS: MA/Nurse reviews call reason
         ↓                              ↓
PROCESS: Document              DECISION: Is provider input needed?
(light blue box)                   (beige diamond)
         ↓                         ↓           ↓
END (green oval)              [No]          [Yes]
                                ↓              ↓
                    PROCESS: MA/Nurse     PROCESS: Message sent to
                    provides advice or    provider inbox in EHR
                    schedules follow-up   (PEACH/SALMON - problem area)
                    (light blue box)            ↓
                              ↓           PROCESS: Provider reviews message
                    PROCESS: Document call       ↓
                              ↓           DECISION: Is issue urgent or routine?
                    END (green oval)        (beige diamond)
                                              ↓           ↓
                                         [Urgent]    [Routine]
                                              ↓           ↓
                                    PROCESS: Provider/MA   PROCESS: Provider
                                    calls patient          responds later
                                    same day               1-2 days delay
                                    (peach box)            (peach box)
                                              ↓                 ↓
                                    PROCESS: Document      PROCESS: Document
                                              ↓                 ↓
                                    END (green oval)       END (green oval)
```

### Problem Areas Highlighted (Peach/Salmon Boxes):
1. **"Message sent to provider inbox in EHR"** - Indicates bottleneck
2. **"Provider/MA calls patient same day"** - Urgent path (resource intensive)
3. **"Provider responds later 1-2 days delay"** - Routine path showing explicit delay

### Key Decision Points:
1. Administrative vs Clinical call routing
2. Whether provider input is needed
3. Urgent vs Routine classification

### Identified Bottlenecks:
- EHR inbox backlog creates delays
- No prioritization system visible
- Manual handoffs between front desk → MA/Nurse → Provider

---

## SLIDE 9 - Flowchart: Test Result Communication

### Visual Elements
- **Shape Colors:**
  - Start/End nodes: Light green with green border (oval)
  - Process boxes: Light blue/white OR light yellow (rectangle)
  - Decision diamonds: Cream/beige with black border
  - Problem area boxes: Peach/salmon AND pink/rose colors

### Complete Process Flow

```
START: Lab completes test (green oval, left side)
         ↓
PROCESS: Result uploaded to EHR (light blue box)
         ↓
PROCESS: Provider reviews result (light blue box)
         ↓
DECISION: Is result normal or abnormal? (beige diamond)
         ↓                              ↓
    [Normal]                       [Abnormal]
         ↓                              ↓
PROCESS: Provider creates         PROCESS: Provider instructs
patient message or portal         nurse to call patient
note (often delayed)              (light blue box)
(YELLOW - highlighting issue)           ↓
         ↓                        PROCESS: Nurse calls patient
END (green oval)                  (light blue box)
                                        ↓
                                  DECISION: Was patient reached?
                                  (beige diamond)
                                        ↓           ↓
                                    [No]          [Yes]
                                        ↓           ↓
                            PROCESS: Leave    PROCESS: Communicate
                            voicemail or      results and next steps
                            create follow-up  (light blue box)
                            task (often             ↓
                            incomplete)       PROCESS: Document
                            (PEACH - problem)       ↓
                                    ↓         END (green oval)
                            PROCESS: Documentation
                            entered in EHR
                            (not always within 48 hrs)
                            (PINK/ROSE - problem area)
```

### Problem Areas Highlighted:
1. **"Provider creates patient message or portal note (often delayed)"** - Yellow box indicating delay
2. **"Leave voicemail or create follow-up task (often incomplete)"** - Peach box indicating failure point
3. **"Documentation entered in EHR (not always within 48 hrs)"** - Pink/rose box indicating timeline failure

### Key Decision Points:
1. Normal vs Abnormal result classification
2. Whether patient was reached

### Identified Bottlenecks:
- Normal results depend on manual provider action (often delayed)
- No auto-release system for normal results
- Failed patient contact leads to incomplete follow-up tasks
- Documentation timing inconsistent

### Annotations on Diagram:
- "(often delayed)" next to normal result communication
- "(often incomplete)" next to voicemail/follow-up task
- "(not always within 48 hrs)" next to documentation step

---

# FISHBONE DIAGRAM

## SLIDE 10 - Fishbone Diagram: Patient Communication and Long Wait Times

### Main Effect (Problem Statement)
**"Long Wait Times and Communication Failures"** (box on right side of diagram)

### Diagram Structure
- Classic Ishikawa/fishbone layout
- Four major bones (categories) connecting to central spine
- Central spine leads to effect box on right
- Categories positioned: People and Procedures (top), Environment and Equipment (bottom)

---

## CATEGORY 1: PEOPLE (Top Left Bone)

### Causes Listed (from top to bottom):
1. **"Understaffed front desk and clinical staff after 35% increase in patient load"**
   - Primary cause - staffing didn't scale with volume

2. **"Lost two experienced medical assistants"**
   - Institutional knowledge loss

3. **"Inconsistent triage roles between nurses and MAs"**
   - Role ambiguity causing delays

4. **"Lack of communication training or cross-coverage"**
   - Skills/capacity gap

---

## CATEGORY 2: PROCEDURES (Top Right Bone)

### Causes Listed (from top to bottom):
1. **"No standardized process for triaging calls or labs"**
   - Process gap - no SOP

2. **"Walk-ins and late arrivals disrupt scheduling flow"**
   - External disruption to planned workflow

3. **"Results communication depends on manual follow-up"**
   - No automation

4. **"Inconsistent documentation of completed calls"**
   - Tracking/accountability gap

---

## CATEGORY 3: ENVIRONMENT (Bottom Left Bone)

### Causes Listed (from top to bottom):
1. **"Increased patient volume with same number of exam rooms and workstations"**
   - Physical capacity constraint

2. **"Post-merger transition rushed into six weeks"**
   - Change management failure

3. **"Physical layout limits visibility and coordination"**
   - Workspace design issue

4. **"High noise/distraction environment contributes to missed communications"**
   - Ambient interference

---

## CATEGORY 4: EQUIPMENT (Bottom Right Bone)

### Causes Listed (from top to bottom):
1. **"EHR inbox backlog no prioritization or automated routing"**
   - Technology limitation

2. **"No auto-release of normal results or reminders"**
   - Missing automation feature

3. **"Phone system not integrated with EHR manual logging"**
   - System integration gap

4. **"Scheduling software doesn't flag overbooked or delayed appointments"**
   - Missing alerting capability

---

## Visual Layout Details:
- Bones angle at approximately 45 degrees to spine
- Each category has a rectangular label box (e.g., "People", "Procedures")
- Individual causes are in smaller rectangular boxes connected to category bones
- Cause boxes are light colored (white/cream) with black text
- Category labels appear to be in accent colors or bolder styling
- Spine runs horizontally across center of diagram
- Effect box on far right is tan/beige colored

---

# SLIDE-BY-SLIDE VISUAL SUMMARY

| Slide | Visual Type | Key Insight |
|-------|-------------|-------------|
| 1 | Title slide | UTHealth Houston branding, blue/orange theme |
| 2 | Bullet list | No diagrams |
| 3 | Bullet list | Targets defined: ≤15 min wait, ≥95% calls, ≥97% results |
| 4 | Bullet list | No diagrams |
| 5 | 4 Control Charts | Patient-facing metrics - all declining post-merger |
| 6 | 3 Control Charts | Staff metrics - rushed feeling increasing, confidence recovering |
| 7 | 3 Control Charts + Summary | Key averages: 36.9 UCL, 82.9%, 88.1% |
| 8 | Process Flowchart | Patient calls - EHR inbox bottleneck identified |
| 9 | Process Flowchart | Test results - manual follow-up failures identified |
| 10 | Fishbone Diagram | 16 root causes across 4 categories |
| 11 | Bullet list | Performance measures framework |
| 12 | Bullet list | Team structure |
| 13 | Bullet list | Change management approach |

---

# TARGETS vs. CURRENT PERFORMANCE

| Metric | Target | Current Average | Gap |
|--------|--------|-----------------|-----|
| Wait Time | ≤15 minutes | ~22-25 minutes | 7-10 min over |
| Calls Returned Same Day | ≥95% | 82.9% | 12.1% below |
| Results in 48h | ≥97% | 88.1% | 8.9% below |
| Patient Satisfaction | >90% (implied) | ~78-82% | ~10% below |

---

# REGULATORY REFERENCES SHOWN

- CMS CAHPS for Clinician & Group
- The Joint Commission PC.02.03.01
- CMS eCQM EHRA1
- CMS Value-Based Purchasing
- CAHPS Communication composite
- CAHPS Access to Care benchmarks

---

*Document generated for visual consistency reference*
*Last updated: December 2024*
