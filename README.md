# Amazigh-Philologia

Research tools and computational implementations for Amazigh philology and epigraphy.

## EMP (Exclusion Matrix Protocol)

Computational implementation of the Exclusion Matrix Protocol for segmenting Libyco-Amazigh scriptura continua inscriptions.

### Overview

EMP generates Complete Lexical Segmentation Sets (CLSS) through:
- **Tier 1:** Bare root validation against cross-dialectal lexicon (705 Hdaddou roots)
- **Tier 2:** Morphological pattern recognition (9 productive Amazigh patterns)
- **MI Ranking:** Monoconsonantal Index for plausibility assessment

### Installation

No external dependencies required. Uses Python 3.8+ standard library only.
```bash
git clone https://github.com/aelhaloui-del/Amazigh-Philologia.git
cd Amazigh-Philologia
```

### Quick Start

**Basic Usage:**
```python
from emp_tier2 import run_emp

# Analyze an inscription
inscription = "WSKWSRZMNMRW"  # IKKIS 1 Line 2
result = run_emp(inscription)
print(result)
```

**Command Line:**
```bash
python emp_tier2.py.py
# Enter inscription when prompted
```

### Repository Contents

**EMP Implementation:**
- `emp_tier1.py.py` - Root-only segmentation engine (Tier 1 validation)
- `emp_tier2.py.py` - Two-tier segmentation with morphological patterns

### Algorithm

EMP implements a three-stage protocol:

1. **Partition Generation** - Binary boundary encoding (2^(n-1) partitions)
2. **Two-Tier Validation** - Lexical validation via bare roots + morphological decomposition
3. **MI Classification** - Non-exclusionary ranking by monoconsonantal index

**Performance:**
- n=6 (CALE3_1): 32 partitions, <0.1 seconds
- n=12 (IKKIS 1): 2,048 partitions, ~2 seconds
- Practical limit: n ≈ 20 graphemes

### Citation

If you use this code in your research, please cite:
```bibtex
@article{elhaloui2026emp,
  author = {El Haloui, Abdellah},
  title = {Exclusion Matrix Protocol for Libyco-Amazigh Inscription Segmentation},
  journal = {[To be updated upon publication]},
  year = {2026},
  note = {Code: https://github.com/aelhaloui-del/Amazigh-Philologia}
}
```

### License

MIT License

### Author

**Prof. Abdellah El Haloui**  
Faculty of Letters and Humanities  
Cadi Ayyad University, Marrakech  
📧 a.elhaloui@uca.ac.ma

### Acknowledgments

Lexicon: Hdaddou (2008), *Dictionnaire des racines berbères communes*  
Case studies: IKKIS 1 (Rodrigue 2003), CALE3_1 (Pichler 2007)
```

3. **Scroll down and click the green "Commit changes" button**

---

## **✅ THAT'S IT!**

After you add the README, your repository will be complete and ready to cite in your article!

**You can skip the examples folder for now** - the README and the two Python files are the essential parts.

---

## **📝 ADD TO YOUR ARTICLE (Section 8.2):**

Once the README is added, put this in your article as **Section 8.2:**
```
8.2 Code Availability

Complete Python implementation available at:
https://github.com/aelhaloui-del/Amazigh-Philologia
(MIT License)

The repository includes emp_tier1.py.py (root-only segmentation) 
and emp_tier2.py.py (two-tier segmentation with morphological 
patterns). Installation requires Python 3.8+ with no external 
dependencies. The IKKIS 1 analysis can be reproduced by running 
the Tier 2 implementation with the inscription "WSKWSRZMNMRW".
