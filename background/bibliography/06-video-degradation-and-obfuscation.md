# Does blurring protect people?

Privadome references: `[40]`, `[105]` (p. 39).
Read first: [video sanitisation](../10-video-sanitisation.md).
Slides: [11 PD-ROS](../../slides/pages/11-pdros.md), [13 limitations](../../slides/pages/13-limitations.md).

## 1. What the cited works say

| | Dimiccoli et al. 2017 `[40]` | Yang et al. 2022 `[105]` | McPherson et al. 2016 (not cited by Privadome) |
|---|---|---|---|
| Question | Do people accept wearable cameras more if the picture is blurred? | Does hiding faces harm object recognition? | Can a neural network see through the blur? |
| Method | Survey of 640 people; whole picture blurred | ImageNet with faces blurred or covered | Networks trained on obfuscated pictures |
| Result | Willingness rises from 36% to 54% with the strongest blur; 38% still object | Accuracy falls by at most 1% | Yes: faces and objects are recognised |
| Side result | A network trained on sharp pictures loses accuracy on strongly blurred ones: from 85% to 16% on one dataset, from 88% to 67% on the other | An automatic face detector alone was not enough; people corrected its errors | – |

## 2. How Privadome uses them

Page 39 justifies the box blur with both cited works:

| Claim | Correct? |
|---|---|
| A simple blur "can improve the perception of privacy" `[40]` | Yes. It is about *perception*, for still pictures and a much stronger blur |
| "some facial features can still be identified with blurring" `[105]` | Not in that paper. McPherson et al. show it ([errata](../../analysis/paper-errata.md) E7) |

**Consequences for PD-ROS** (own analysis):
- Blurring the whole frame misses nobody, but an obstacle detector trained on sharp video could fail on it.
- Blurring only the faces keeps the video useful, but needs a detector that misses nobody. Yang et al. needed human workers for that; a drone cannot do the same in flight.

## 3. Limitations

- `[40]` measures what people say, not what an attacker can do.
- `[105]` leaves the evaluation of privacy "beyond the scope of this paper" (§2).

## 4. Self-check

| Question | Where to find the answer |
|---|---|
| Which paper shows recognition through blur? | McPherson et al. 2016 |
| Why is blurring only faces difficult on a drone? | Section 2 |

## 5. References

`dimiccoli2017degradation`, `yang2022faceobf`, `mcpherson2016defeating`, `pillai2024privadome`.
