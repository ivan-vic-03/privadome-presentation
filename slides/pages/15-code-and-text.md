---
class: deck-table
clicks: 1
table: true
section: 'Results & Limits'
---

# The published code falls short; the text contains slips

<div class="deck-three deck-two deck-gaps" style="margin-top: 64px">
  <div>
    <div class="deck-key">Code <span class="deck-sub">(run in part)</span></div>
    <ul>
      <li>regulator can locate the citizen</li>
      <li>nearness test fails: 32-bit overflow</li>
      <li>audit trail not implemented</li>
    </ul>
  </div>
  <div v-click>
    <div class="deck-key">Text</div>
    <ul>
      <li>FAA rule: broadcast, no reporting</li>
      <li>GDPR also protects bystanders</li>
      <li>the one test error: false negative</li>
    </ul>
  </div>
</div>

<Cite>Own analysis. Code: Zenodo 10.5281/zenodo.6442206; R2, R5, R23 in analysis/artifact-review.md, scripts/check_artifact.py.<br>Text: pp. 30, 31, 37; 86 FR 4393; GDPR Art. 4(1); E2, E5, N1 in analysis/paper-errata.md.</Cite>

<!--
- faults of the prototype, not of the design
- MPC programs run; drone code mostly read
- outputs go to both parties, citizen's mask missing
- also: citizen can locate every drone
- drone 50 m away: "far"; 5 km away: "near"
- manifest echoed back: not stored, not signed
- click: text; FAA: regulator needs network Remote ID or UTM
- paper calls the missed person a false positive (p. 37)
- close: back to 88%: now a citizen can check
-->
