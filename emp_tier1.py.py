#!/usr/bin/env python3
"""
EMP (Exclusion Matrix Protocol) - Root-Only Segmentation Engine
================================================================
Generates all lexically valid segmentations of a consonantal inscription
using bare root validation against the embedded Hdaddou cross-dialectal
lexicon (705 roots). Outputs are grouped by Monoconsonantal Index (MI).

Usage:
    python emp_root_segmentation.py
    (Then enter a consonantal sequence when prompted)

    Or modify the INSCRIPTION variable at the bottom of this file.

Author: Prof. Abdellah El Haloui
        Faculty of Letters and Humanities, Cadi Ayyad University, Marrakech
"""

# ============================================================
# EMBEDDED HDADDOU LEXICON (705 roots)
# Source: Hdaddou (2013) - Dictionnaire des racines berbères communes
# Criterion: Roots attested in ≥2 dialectal zones across 5 major
#            Amazigh regions (Southern/Tuareg, Eastern, North Saharan,
#            Western, Zenaga)
# ============================================================

LEX = {
    "B", "BBW", "BD", "BDD", "BDDL", "BDG", "BDR", "BDŠL", "BGR", "BGS",
    "BḤ", "BḤR", "BḤY", "BKK", "BKY", "BL", "BLɁ", "BLC", "BLG", "BLGM",
    "BLḤ", "BLL", "BLS", "BLʕA", "BLY", "BN", "BNɁ", "BNDṚ", "BNG", "BNN",
    "BNY", "BR", "BRɁ", "BRCC", "BRD", "BRG", "BRGL", "BRK", "BRKK", "BRKS",
    "BRM", "BRN", "BRQ", "BRṚ", "BRŠK", "BRT", "BRY", "BRZ", "BS", "BSBR",
    "BSGL", "BSL", "BSM", "BSR", "BTK", "BTL", "BTṬ", "BTW", "BTY", "BXS",
    "BZ", "BZG", "BZZ", "BʕĐ", "BʕR", "BʕZ", "BʕƔ",
    "CC", "CCF", "CCM", "CCR", "CCT", "CCWR", "CD", "CḌ", "CFLɁ", "CGB",
    "CGD", "CGM", "CGN", "CGWR", "CKL", "CKM", "CKR", "CKSF", "CKW", "CL",
    "CLB", "CLC", "CLFL", "CLḤ", "CLK", "CLM", "CLT", "CLWC", "CM", "CMM",
    "CMRY", "CMṬR", "CN", "CNF", "CNQB", "CNQT", "CNTR", "CR", "CRCC", "CRD",
    "CRFṬ", "CRG", "CRK", "CRM", "CRSL", "CRT", "CS", "CSBḤ", "CSL", "CST",
    "CŠPT", "CT", "CTW", "CƔ", "CƔB", "CƔND", "CƔWR",
    "ĐB", "ĐBR", "ĐḌ", "ĐḌC", "ĐL", "ĐLL", "ĐLM", "ĐM", "ĐMM", "ĐMT",
    "ĐN", "ĐR", "ĐRB", "ĐRF", "ĐRFT", "ĐRM", "ĐRWD", "ĐS", "ĐW", "ĐZ",
    "D", "DB", "DBL", "DBZ", "DCC", "DD", "DḌ", "DDDM", "DFL", "DG", "DGR",
    "DGS", "DGZ", "DḤ", "DḤW", "DKL", "DKR", "DL", "DLB", "DLC", "DLD",
    "DLM", "DM", "DMɁ", "DMC", "DMM", "DMR", "DN", "DR", "DRB", "DRS", "DRʕ",
    "DS", "DSL", "DSR", "DW", "DWḤ", "DWL", "DWR", "DWS", "DY", "DZ",
    "FB", "FD", "FG", "FḤL", "FK", "FKR", "FL", "FLɁ", "FLK", "FLS", "FLY",
    "FN", "FNZ", "FR", "FRḤ", "FRS", "FRX", "FSX", "FSY", "FṬR", "FW", "FY",
    "FZ", "FZR",
    "G", "GB", "GBR", "GD", "GDL", "GDM", "GDR", "GḌ", "GF", "GG", "GGM",
    "GGR", "GGW", "GGY", "GGZ", "GḤ", "GḤR", "GKWL", "GL", "GLB", "GLD",
    "GLF", "GLM", "GLS", "GLT", "GLZ", "GM", "GMR", "GMRT", "GMS", "GN",
    "GNT", "GNW", "GNZ", "GR", "GRB", "GRC", "GRD", "GRM", "GRMḌ", "GRS",
    "GRZ", "GS", "GST", "GSY", "GT", "GTT", "GW", "GWD", "GWR", "GWS", "GWY",
    "GY", "GYD", "GZ", "GZL", "GZM", "GZR", "GZZ", "GŽRL",
    "Ɣ", "ƔB", "ƔBL", "ƔBN", "ƔBR", "ƔBY", "ƔD", "ƔDL", "ƔDM", "ƔDR",
    "ƔF", "ƔG", "ƔL", "ƔLD", "ƔLF", "ƔLM", "ƔLMḌ", "ƔLS", "ƔLY", "ƔLZ",
    "ƔM", "ƔMD", "ƔMR", "ƔMZ", "ƔN", "ƔNM", "ƔNY", "ƔR", "ƔRB", "ƔRBL",
    "ƔRD", "ƔRF", "ƔRFT", "ƔRM", "ƔRMC", "ƔRMY", "ƔRS", "ƔRSN", "ƔRZ",
    "ƔS", "ƔSL", "ƔSR", "ƔṬ", "ƔṬS", "ƔW", "ƔWD", "ƔWL", "ƔWR", "ƔWS",
    "ƔY", "ƔYD", "ƔYL", "ƔYY", "ƔZ", "ƔZR", "ƔZZ",
    "ḤB", "ḤBS", "ḤBṬ", "ḤD", "ḤDD", "ḤDR", "ḌG", "ḌGR", "ḤKM", "ḤL",
    "ḤLB", "ḤLF", "ḤLK", "ḤLL", "ḤLW", "ḤLY", "ḤM", "ḤMD", "ḤML", "ḤMM",
    "ḤMR", "ḤMY", "ḤMZ", "ḤN", "ḤNS", "ḤR", "ḤRB", "ḤRC", "ḤRD", "ḤRG",
    "ḤRK", "ḤRM", "ḤRQ", "ḤRR", "ḤRS", "ḤRT", "ḤRṬ", "ḤRZ", "ḤS", "ḤSB",
    "ḤSD", "ḤSR", "ḤSS", "ḤSW", "ḤSY", "ḤṬB", "ḤṬM", "ḤW", "ḤWC", "ḤWṬ",
    "ḤY", "ḤZ", "ḤZM", "ḤZN",
    "J", "JB", "JBD", "JBR", "JḌ", "JḌR", "JF", "JḤD", "JL", "JLD", "JLY",
    "JM", "JMC", "JN", "JR", "JRB", "JRBT", "JRD", "JRF", "JRḤ", "JRY",
    "JS", "JW", "JWḤ",
    "K", "KB", "KBD", "KBR", "KBW", "KBY", "KBZ", "KC", "KD", "KDR", "KF",
    "KFL", "KK", "KKR", "KKS", "KKW", "KL", "KLB", "KLD", "KLF", "KLM",
    "KLS", "KLX", "KM", "KMD", "KMR", "KMY", "KMZ", "KN", "KNF", "KNS",
    "KNT", "KNZ", "KR", "KRC", "KRD", "KRF", "KRK", "KRM", "KRR", "KRS",
    "KRT", "KRZ", "KS", "KSB", "KSD", "KSM", "KT", "KTB", "KTM", "KW",
    "KWL", "KWR", "KWY", "KY", "KZ", "KZM",
    "L", "LB", "LBBL", "LBD", "LBDL", "LBG", "LBN", "LBRK", "LBS", "LBṬ",
    "LD", "LF", "LFɁ", "LFD", "LFT", "LFY", "LG", "LGB", "LGD", "LGRS",
    "LGWM", "LGZ", "LḤ", "LḤBD", "LḤBQ", "LḤḤ", "LḤQL", "LḤS", "LḤY",
    "LK", "LKM", "LL", "LLB", "LLS", "LM", "LMD", "LMẒL", "LMZ", "LS",
    "LSN", "LṬ", "LW", "LWḤL", "LWY", "LY", "LZ", "LẒM", "LẒY", "LƔ",
    "M", "MB", "MCC", "MD", "MDL", "MḌ", "MḌR", "MF", "MG", "MGL", "MGR",
    "MḤ", "MK", "MKS", "ML", "MLɁS", "MLḤ", "MLL", "MLS", "MLY", "MM", "MN",
    "MNC", "MR", "MRD", "MRG", "MRR", "MRW", "MRY", "MRZ", "MS", "MSD",
    "MSL", "MSLY", "MSN", "MST", "MSX", "MSY", "MṬR", "MW", "MWḤ", "MWL",
    "MWS", "MY", "MZ", "MZG", "MZL", "MZWG", "MẒY", "MƔ",
    "N", "NB", "NBH", "NBṬ", "NC", "ND", "NḌ", "NF", "NFD", "NFS", "NG",
    "NGB", "NGD", "NGR", "NGS", "NGZ", "NḤ", "NḤR", "NK", "NKD", "NKR",
    "NL", "NM", "NN", "NS", "NSL", "NṬ", "NW", "NWL", "NY", "NZ", "NZG",
    "NZL", "NƔ",
    "Q", "QB", "QBL", "QBR", "QC", "QD", "QDC", "QDR", "QL", "QLB", "QLC",
    "QLɁ", "QLɁY", "QM", "QMR", "QN", "QR", "QRB", "QRC", "QRCB", "QRD",
    "QRM", "QRN", "QRY", "QS", "QṬ", "QṬB", "QṬR", "QṬṬ", "QW", "QY",
    "R", "RB", "RBB", "RBɁ", "RBṬ", "RCC", "RD", "RDM", "RḌ", "RF", "RFL",
    "RG", "RGB", "RGG", "RGM", "RGZ", "RḤ", "RK", "RKB", "RKD", "RKM", "RKN",
    "RKZ", "RL", "RM", "RMD", "RML", "RMṬ", "RN", "RR", "RRYḤ", "RS", "RSL",
    "RSM", "RSN", "RṬB", "RW", "RWḤ", "RY", "RZ", "RZG", "RZM", "RẒ",
    "S", "SB", "SBɁ", "SBB", "SBG", "SBḤ", "SBR", "SBṬ", "SC", "SD", "SDR",
    "SF", "SFD", "SFR", "SG", "SGD", "SGR", "SGS", "SGW", "SḤ", "SḤB", "SḤR",
    "SK", "SKR", "SKW", "SL", "SLF", "SLK", "SLM", "SLṬ", "SLY", "SM", "SMD",
    "SMGL", "SMM", "SMṬ", "SN", "SND", "SNF", "SNT", "SR", "SRɁY", "SRB",
    "SRD", "SRG", "SRḤ", "SRM", "SRS", "SRT", "SS", "SSM", "SSN", "ST", "STY",
    "SW", "SWD", "SWK", "SWL", "SWN", "SWS", "SWY", "SY", "SYF", "SZ", "SẒ",
    "SƔ", "SƔNS",
    "Š", "ŠB", "ŠD", "ŠDR", "ŠF", "ŠG", "ŠḤ", "ŠḤD", "ŠK", "ŠKL", "ŠKR",
    "ŠL", "ŠLḤ", "ŠM", "ŠMM", "ŠN", "ŠR", "ŠRB", "ŠRM", "ŠRT", "ŠṬḤ",
    "ŠW", "ŠWY", "ŠY", "ŠYṬ",
    "Ṭ", "ṬB", "ṬBL", "ṬBQ", "ṬD", "ṬF", "ṬFR", "ṬFY", "ṬG", "ṬḤ", "ṬK",
    "ṬL", "ṬLB", "ṬLQ", "ṬM", "ṬMR", "ṬN", "ṬR", "ṬRB", "ṬRD", "ṬRF",
    "ṬRFŠ", "ṬRQ", "ṬRR", "ṬRY", "ṬS", "ṬW", "ṬWL", "ṬWS", "ṬY", "ṬZ",
    "ṬƔ",
    "W", "WB", "WCC", "WD", "WDD", "WDM", "WDN", "WDR", "WF", "WFK", "WG",
    "WGL", "WGM", "WGR", "WGZ", "WḤ", "WḤD", "WḤS", "WK", "WKD", "WKL",
    "WKR", "WL", "WLF", "WLH", "WLL", "WLY", "WM", "WMD", "WN", "WNS", "WNZ",
    "WR", "WRɁ", "WRD", "WRG", "WRK", "WRM", "WRṬ", "WRY", "WRZ", "WS",
    "WSB", "WSD", "WSF", "WSM", "WSR", "WSS", "WSX", "WT", "WṬN", "WY", "WZ",
    "WZN", "WẒN", "WƔ", "WƔR",
    "X", "XB", "XBZ", "XD", "XDM", "XF", "XL", "XLB", "XLC", "XLɁṬ", "XLF",
    "XLL", "XLṬ", "XM", "XMD", "XMJ", "XMM", "XMS", "XN", "XR", "XRB", "XRC",
    "XRF", "XRM", "XRQ", "XRS", "XRṬM", "XS", "XSR", "XṬ", "XW", "XY", "XZ",
    "XZN", "XZR",
    "Y", "YB", "YBR", "YD", "YDL", "YF", "YFL", "YG", "YGR", "YḤ", "YK",
    "YKR", "YL", "YLB", "YM", "YMD", "YMM", "YN", "YR", "YRB", "YRG", "YRM",
    "YRZ", "YS", "YSL", "YSR", "YṬ", "YW", "YWY", "YY", "YZ", "YZD", "YẒ",
    "YƔ",
    "Z", "ZB", "ZBB", "ZBL", "ZBR", "ZD", "ZDG", "ZDM", "ZF", "ZFR", "ZG",
    "ZGR", "ZGW", "ZḤ", "ZK", "ZKR", "ZL", "ZLF", "ZLG", "ZLM", "ZM", "ZMR",
    "ZN", "ZND", "ZR", "ZRB", "ZRɁ", "ZRC", "ZRF", "ZRG", "ZRM", "ZRQ", "ZṬ",
    "ZW", "ZWG", "ZWR", "ZY", "ZYD", "ZZ", "ZẒ",
    "Ẓ", "ẒB", "ẒD", "ẒF", "ẒG", "ẒḤ", "ẒK", "ẒL", "ẒLM", "ẒM", "ẒN",
    "ẒR", "ẒRB", "ẒRBṬ", "ẒRF", "ẒW", "ẒY",
    "ʕ", "ʕB", "ʕBD", "ʕBR", "ʕD", "ʕDD", "ʕDL", "ʕF", "ʕG", "ʕGD", "ʕGM",
    "ʕGR", "ʕJ", "ʕJB", "ʕJJ", "ʕK", "ʕKZ", "ʕL", "ʕLG", "ʕLQ", "ʕM",
    "ʕMD", "ʕMR", "ʕN", "ʕNQ", "ʕNẒ", "ʕQ", "ʕQB", "ʕQD", "ʕQL", "ʕQR",
    "ʕR", "ʕRB", "ʕRC", "ʕRḌ", "ʕRF", "ʕRJ", "ʕRK", "ʕRM", "ʕRQ", "ʕRY",
    "ʕS", "ʕSL", "ʕṬ", "ʕṬF", "ʕṬN", "ʕṬS", "ʕṬY", "ʕW", "ʕWD", "ʕWJ",
    "ʕWL", "ʕWM", "ʕWR", "ʕWY", "ʕY", "ʕYB", "ʕYD", "ʕYN", "ʕYY", "ʕZ",
    "ʕẒ", "ʕẒM", "DD", "NW"
}


# ============================================================
# GRAPHEME TOKENIZER
# ============================================================
# The inscription uses multi-character graphemes (e.g., Ḥ, Ṭ, Ɣ, ʕ).
# This tokenizer splits an inscription string into a list of graphemes,
# where each grapheme is one symbol as used in Lex.

# Build the set of all unique characters that appear in Lex entries
def _build_grapheme_inventory():
    """Extract all unique graphemes (single symbols) used in Lex."""
    # Multi-char graphemes that must be recognized as single units.
    # These are Unicode characters that appear as single symbols in Lex.
    # Each entry in Lex is a sequence of such graphemes.
    # We detect them by checking which characters appear in Lex.
    chars = set()
    for root in LEX:
        for ch in root:
            chars.add(ch)
    return chars

GRAPHEME_CHARS = _build_grapheme_inventory()


def tokenize(inscription: str) -> list[str]:
    """
    Tokenize an inscription string into a list of graphemes.
    Each grapheme is a single character as used in Lex entries.
    Whitespace is stripped. Case is preserved (Lex uses uppercase).
    """
    result = []
    for ch in inscription.strip():
        if ch in (' ', '\t', '\n', '|', '-'):
            continue  # skip whitespace and boundary markers
        result.append(ch)
    return result


# ============================================================
# STAGE 1: PARTITION GENERATION
# ============================================================

def generate_partitions(graphemes: list[str]) -> list[list[str]]:
    """
    Generate all 2^(n-1) partitions of the grapheme list using
    binary boundary encoding.

    Each partition is a list of segments (strings).
    """
    n = len(graphemes)
    if n == 0:
        return []
    if n == 1:
        return [["".join(graphemes)]]

    num_partitions = 1 << (n - 1)  # 2^(n-1)
    partitions = []

    for i in range(num_partitions):
        segments = []
        current_segment = graphemes[0]

        for pos in range(1, n):
            # Check if bit (pos-1) is set → boundary at this position
            if i & (1 << (pos - 1)):
                segments.append(current_segment)
                current_segment = graphemes[pos]
            else:
                current_segment += graphemes[pos]

        segments.append(current_segment)  # append last segment
        partitions.append(segments)

    return partitions


# ============================================================
# STAGE 2: BARE ROOT VALIDATION
# ============================================================

def validate_partition(partition: list[str], lex: set[str]) -> bool:
    """
    A partition is valid if and only if EVERY segment is in Lex.
    Root-only validation (no morphological patterns).
    """
    return all(seg in lex for seg in partition)


def get_valid_segmentations(partitions: list[list[str]],
                            lex: set[str]) -> list[list[str]]:
    """Return all partitions where every segment is a bare root in Lex."""
    return [p for p in partitions if validate_partition(p, lex)]


# ============================================================
# STAGE 3: MONOCONSONANTAL INDEX (MI) RANKING
# ============================================================

def calculate_mi(partition: list[str]) -> int:
    """
    MI(S) = count of segments with length 1 (single-grapheme segments).

    Note: "length" here means number of graphemes in the segment,
    which corresponds to consonantal length since Lex is consonantal.
    However, some graphemes are multi-byte Unicode characters.
    We count the number of characters as they appear in the tokenized
    form — since each character in the segment is one grapheme from Lex.
    """
    return sum(1 for seg in partition if len(seg) == 1)


def group_by_mi(segmentations: list[list[str]]) -> dict[int, list[list[str]]]:
    """Group valid segmentations by MI value."""
    groups = {}
    for seg in segmentations:
        mi = calculate_mi(seg)
        if mi not in groups:
            groups[mi] = []
        groups[mi].append(seg)
    return dict(sorted(groups.items()))


# ============================================================
# OUTPUT FORMATTING
# ============================================================

def format_results(inscription: str, graphemes: list[str],
                   partitions: list[list[str]],
                   valid: list[list[str]],
                   mi_groups: dict[int, list[list[str]]]) -> str:
    """Format EMP results as a clean text listing."""

    n = len(graphemes)
    total_partitions = len(partitions)
    total_valid = len(valid)
    pct_valid = (total_valid / total_partitions * 100) if total_partitions > 0 else 0
    pct_excluded = 100 - pct_valid

    lines = []
    sep = "=" * 70
    thin = "-" * 70

    lines.append(sep)
    lines.append("EMP ANALYSIS RESULTS — Root-Only Segmentation")
    lines.append(sep)
    lines.append(f"Inscription:     {inscription}")
    lines.append(f"Graphemes:       {' '.join(graphemes)}")
    lines.append(f"Length:          {n} graphemes")
    lines.append(f"Dictionary:      Hdaddou ({len(LEX)} roots)")
    lines.append(f"Mode:            Root-only (bare roots, no morphological patterns)")
    lines.append(f"Vowel sens.:     Insensitive (Lex is consonantal)")
    lines.append(sep)
    lines.append("")

    # Stage 1
    lines.append("STAGE 1: PARTITION GENERATION")
    lines.append(thin)
    lines.append(f"Total partitions: {total_partitions}  (2^{n-1})")
    lines.append("")

    # Stage 2
    lines.append("STAGE 2: BARE ROOT VALIDATION")
    lines.append(thin)
    lines.append(f"Valid segmentations (CLSS):  {total_valid}  ({pct_valid:.1f}%)")
    lines.append(f"Excluded (OOV):              {total_partitions - total_valid}  ({pct_excluded:.1f}%)")
    lines.append("")

    # Stage 3
    lines.append("STAGE 3: MI RANKING")
    lines.append(thin)
    if not mi_groups:
        lines.append("No valid segmentations found.")
        lines.append("")
        lines.append("⚠ EMPTY CLSS — This may indicate lexical coverage limitations.")
        lines.append("  Consider expanding the dictionary or verifying the input sequence.")
    else:
        lines.append("MI Distribution:")
        for mi_val, segs in mi_groups.items():
            pct = len(segs) / total_valid * 100
            label = " ← HIGHEST PLAUSIBILITY" if mi_val == min(mi_groups.keys()) else ""
            lines.append(f"  MI-{mi_val}: {len(segs):>5} segmentation(s)  "
                         f"({pct:5.1f}%){label}")
        lines.append("")

        # List segmentations by MI group
        for mi_val, segs in mi_groups.items():
            lines.append(sep)
            if mi_val == min(mi_groups.keys()):
                lines.append(f"MOST PLAUSIBLE SEGMENTATIONS (MI-{mi_val})")
            else:
                lines.append(f"SEGMENTATIONS AT MI-{mi_val}")
            lines.append(sep)
            lines.append("")

            for idx, seg in enumerate(segs, 1):
                seg_display = " | ".join(seg)
                lengths = " + ".join(str(len(s)) for s in seg)
                lines.append(f"  {idx:>4}. {seg_display}")
                lines.append(f"        Segment lengths: {lengths}")
                lines.append("")

    lines.append(sep)
    lines.append("END OF ANALYSIS")
    lines.append(sep)

    return "\n".join(lines)


# ============================================================
# MAIN EXECUTION
# ============================================================

def run_emp(inscription: str) -> str:
    """
    Execute the full EMP root-only protocol on an inscription string.
    Returns formatted results as a string.
    """
    # Tokenize
    graphemes = tokenize(inscription)

    if not graphemes:
        return "ERROR: Empty inscription after tokenization."

    if len(graphemes) > 20:
        print(f"⚠ WARNING: Sequence length {len(graphemes)} will generate "
              f"{2**(len(graphemes)-1):,} partitions. This may take time.")

    # Stage 1: Generate all partitions
    partitions = generate_partitions(graphemes)

    # Stage 2: Validate (root-only)
    valid = get_valid_segmentations(partitions, LEX)

    # Stage 3: MI ranking
    mi_groups = group_by_mi(valid)

    # Format output
    return format_results(inscription, graphemes, partitions, valid, mi_groups)


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":
    print()
    print("EMP (Exclusion Matrix Protocol) — Root-Only Segmentation Engine")
    print("=" * 70)
    print("Enter a consonantal inscription using Lex symbols (uppercase).")
    print("Type 'quit' to exit.")
    print()

    while True:
        inscription = input("Inscription > ").strip()
        if inscription.lower() in ('quit', 'exit', 'q'):
            break
        if not inscription:
            continue

        result = run_emp(inscription)
        print()
        print(result)
        print()
