```mermaid
flowchart TD
    START([🌙 START\nOpening]) --> A1_OPEN

    subgraph AXIS1["AXIS 1 — LOCUS  Victim ↔ Victor"]
        A1_OPEN[/A1_OPEN\nHow was your day?\n5 options/]
        A1_OPEN --> A1_D1{Decision}
        A1_D1 -->|Productive / Surprising| A1_Q_AGENCY_HIGH[/A1_Q_AGENCY_HIGH\nWhat made it work?\n4 options/]
        A1_D1 -->|Mixed| A1_Q_AGENCY_MID[/A1_Q_AGENCY_MID\nWhen things slipped?\n4 options/]
        A1_D1 -->|Tough / Frustrating| A1_Q_AGENCY_LOW[/A1_Q_AGENCY_LOW\nWhere did mind go?\n4 options/]

        A1_Q_AGENCY_HIGH --> A1_D2_HIGH{Decision}
        A1_D2_HIGH -->|Own choices| A1_R_INT_STRONG[["◆ Reflection\nStrong internal"]]
        A1_D2_HIGH -->|Team / Lucky| A1_R_INT_SHARED[["◆ Reflection\nShared internal"]]

        A1_Q_AGENCY_MID --> A1_D2_MID{Decision}
        A1_D2_MID -->|Controlled / Paused| A1_R_INT_MODERATE[["◆ Reflection\nModerate internal"]]
        A1_D2_MID -->|Annoyed / Pushed through| A1_R_EXT_MODERATE[["◆ Reflection\nModerate external"]]

        A1_Q_AGENCY_LOW --> A1_D2_LOW{Decision}
        A1_D2_LOW -->|Could still do something| A1_R_INT_HIDDEN[["◆ Reflection\nHidden internal"]]
        A1_D2_LOW -->|Blamed others / Shut down| A1_R_EXT_STRONG[["◆ Reflection\nStrong external"]]

        A1_R_INT_STRONG & A1_R_INT_SHARED & A1_R_INT_MODERATE & A1_R_EXT_MODERATE & A1_R_INT_HIDDEN & A1_R_EXT_STRONG --> A1_Q_CHOICE

        A1_Q_CHOICE[/A1_Q_CHOICE\nMoment of choice today?\n4 options/] --> A1_D3{Decision}
        A1_D3 -->|Responded well| BRIDGE_1_2_A[Bridge A\nActive framing]
        A1_D3 -->|Reacted / Held back| BRIDGE_1_2_B[Bridge B\nHonest framing]
    end

    BRIDGE_1_2_A & BRIDGE_1_2_B --> A2_OPEN

    subgraph AXIS2["AXIS 2 — ORIENTATION  Entitlement ↔ Contribution"]
        A2_OPEN[/A2_OPEN\nRole in one interaction?\n4 options/]
        A2_OPEN --> A2_D1{Decision}
        A2_D1 -->|Helping| A2_Q_CONTRIB_HIGH[/A2_Q_CONTRIB_HIGH\nAsked or offered?\n4 options/]
        A2_D1 -->|Just what was asked| A2_Q_CONTRIB_MID[/A2_Q_CONTRIB_MID\nCould you have done more?\n4 options/]
        A2_D1 -->|Getting / Credit| A2_Q_ENTITLE[/A2_Q_ENTITLE\nDeserved or advocating?\n4 options/]

        A2_Q_CONTRIB_HIGH --> A2_D2_CONTRIB{Decision}
        A2_D2_CONTRIB -->|Noticed / Went further| A2_R_CONTRIB_STRONG[["◆ Reflection\nStrong contribution"]]
        A2_D2_CONTRIB -->|Asked / Reciprocal| A2_R_CONTRIB_MODERATE[["◆ Reflection\nModerate contribution"]]

        A2_Q_CONTRIB_MID --> A2_D2_MID{Decision}
        A2_D2_MID -->|Yes / Maybe| A2_R_MID_AWARE[["◆ Reflection\nGap-aware"]]
        A2_D2_MID -->|Stretched thin / Unsure| A2_R_MID_CAPACITY[["◆ Reflection\nCapacity limit"]]

        A2_Q_ENTITLE --> A2_D2_ENTITLE{Decision}
        A2_D2_ENTITLE -->|Fairness focus / Unsure| A2_R_ENTITLE_AWARE[["◆ Reflection\nEntitlement-aware"]]
        A2_D2_ENTITLE -->|Deserved / Advocating| A2_R_ENTITLE_MODERATE[["◆ Reflection\nModerate entitlement"]]

        A2_R_CONTRIB_STRONG & A2_R_CONTRIB_MODERATE & A2_R_MID_AWARE & A2_R_MID_CAPACITY & A2_R_ENTITLE_AWARE & A2_R_ENTITLE_MODERATE --> A2_Q_EXTRA

        A2_Q_EXTRA[/A2_Q_EXTRA\nDid you give extra?\n4 options/] --> A2_D3{Decision}
        A2_D3 -->|Yes / Somewhat| BRIDGE_2_3_A[Bridge A\nGiving frame]
        A2_D3 -->|No / Lane only| BRIDGE_2_3_B[Bridge B\nSurviving frame]
    end

    BRIDGE_2_3_A & BRIDGE_2_3_B --> A3_OPEN

    subgraph AXIS3["AXIS 3 — RADIUS  Self-Centric ↔ Altrocentric"]
        A3_OPEN[/A3_OPEN\nWhose situation in focus?\n4 options/]
        A3_OPEN --> A3_D1{Decision}
        A3_D1 -->|Just mine| A3_Q_SELF[/A3_Q_SELF\nAnyone else affected?\n4 options/]
        A3_D1 -->|Me + one person| A3_Q_DYADIC[/A3_Q_DYADIC\nDid awareness become action?\n4 options/]
        A3_D1 -->|Team / Client| A3_Q_WIDE[/A3_Q_WIDE\nDid concern shape choices?\n4 options/]

        A3_Q_SELF --> A3_D2_SELF{Decision}
        A3_D2_SELF -->|Barely noticed| A3_R_SELF_AWARE[["◆ Reflection\nGap noticed"]]
        A3_D2_SELF -->|Noticed, no bandwidth| A3_R_SELF_STRETCH[["◆ Reflection\nCapacity-limited"]]
        A3_D2_SELF -->|Genuinely separate| A3_R_SELF_CONTEXT[["◆ Reflection\nContext legitimate"]]

        A3_Q_DYADIC --> A3_D2_DYADIC{Decision}
        A3_D2_DYADIC -->|Took action| A3_R_DYADIC_ACTIVE[["◆ Reflection\nActive empathy"]]
        A3_D2_DYADIC -->|Aware only| A3_R_DYADIC_PASSIVE[["◆ Reflection\nPassive awareness"]]

        A3_Q_WIDE --> A3_D2_WIDE{Decision}
        A3_D2_WIDE -->|Decisions changed| A3_R_WIDE_ALIGNED[["◆ Reflection\nConcern → action"]]
        A3_D2_WIDE -->|Gap between stated/actual| A3_R_WIDE_GAP[["◆ Reflection\nValue-practice gap"]]

        A3_R_SELF_AWARE & A3_R_SELF_STRETCH & A3_R_SELF_CONTEXT & A3_R_DYADIC_ACTIVE & A3_R_DYADIC_PASSIVE & A3_R_WIDE_ALIGNED & A3_R_WIDE_GAP --> A3_Q_MEANING

        A3_Q_MEANING[/A3_Q_MEANING\nDid today feel meaningful?\n4 options/] --> A3_D3{Decision}
        A3_D3 -->|Yes — clearly| SUMMARY_STRONG[["✦ Summary\nStrong all-axes"]]
        A3_D3 -->|Briefly| SUMMARY_MODERATE[["✦ Summary\nModerate"]]
        A3_D3 -->|No / Transactional| SUMMARY_LOW[["✦ Summary\nHonest low"]]
    end

    SUMMARY_STRONG & SUMMARY_MODERATE & SUMMARY_LOW --> END([Good night.\nSee you tomorrow.])

    style AXIS1 fill:#1a1a2e,stroke:#4a4a8a,color:#ccd
    style AXIS2 fill:#1a2e1a,stroke:#4a8a4a,color:#cdc
    style AXIS3 fill:#2e1a1a,stroke:#8a4a4a,color:#dcc
    style START fill:#2a2a4a,stroke:#6a6aaa,color:#eef
    style END fill:#2a2a4a,stroke:#6a6aaa,color:#eef
```
