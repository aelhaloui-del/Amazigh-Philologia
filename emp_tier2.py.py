#!/usr/bin/env python3
"""
EMP (Exclusion Matrix Protocol) - Two-Tier Segmentation Engine
================================================================
Generates all lexically valid segmentations of a consonantal inscription
using two-tier validation:
  Tier 1: Bare root checking against embedded Hdaddou lexicon
  Tier 2: Morphological pattern recognition (9 productive patterns)

Outputs are grouped by Monoconsonantal Index (MI), with morphological
decomposition shown for each segment.

Usage:
    python emp_morphology_segmentation.py
    (Then enter a consonantal sequence when prompted)

    Or modify and call run_emp() directly.

Author: Prof. Abdellah El Haloui
        Faculty of Letters and Humanities, Cadi Ayyad University, Marrakech
"""

# ============================================================
# EMBEDDED HDADDOU LEXICON (SCDD)
# Source: Hdaddou (2013) - Dictionnaire des racines berbères communes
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
    "ʕWL", "ʕWM", "ʕWR", "ʕWY", "ʕY", "ʕYB", "ʕYD", "ʕYN", "ʕYY", "ʕZ", "NW"
    "ʕẒ", "ʕẒM", "DD"
}


# ============================================================
# MORPHOLOGICAL PATTERN DEFINITIONS
# ============================================================
# 9 productive Amazigh patterns, checked hierarchically from
# most specific to least specific.
# All patterns require extracted root to have >= 2 consonants.
#
# Pattern tuple format: (name, description, check_function)
# check_function(segment, lex) -> (root, decomposition_string) or None

def _check_t_x_tn(seg, lex):
    """T-X-TN: Plural feminine circumfix t-...-tn"""
    if len(seg) >= 5 and seg[0] == 'T' and seg[-2:] == 'TN':
        root = seg[1:-2]
        if len(root) >= 2 and root in lex:
            return (root, f"t-{root}-tn")
    return None

def _check_t_x_t(seg, lex):
    """T-X-T: Singular feminine circumfix t-...-t"""
    if len(seg) >= 4 and seg[0] == 'T' and seg[-1] == 'T':
        root = seg[1:-1]
        if len(root) >= 2 and root in lex:
            return (root, f"t-{root}-t")
    return None

def _check_t_x_n(seg, lex):
    """T-X-N: Feminine circumfix t-...-n"""
    if len(seg) >= 4 and seg[0] == 'T' and seg[-1] == 'N':
        root = seg[1:-1]
        if len(root) >= 2 and root in lex:
            return (root, f"t-{root}-n")
    return None

def _check_t_x(seg, lex):
    """T-X: Feminine prefix t-"""
    if len(seg) >= 3 and seg[0] == 'T':
        root = seg[1:]
        if len(root) >= 2 and root in lex:
            return (root, f"t-{root}")
    return None

def _check_x_win(seg, lex):
    """X-WIN: Plural masculine suffix -win"""
    if len(seg) >= 5 and seg[-3:] == 'WIN':
        root = seg[:-3]
        if len(root) >= 2 and root in lex:
            return (root, f"{root}-win")
    return None

def _check_x_n(seg, lex):
    """X-N: Plural masculine suffix -n"""
    if len(seg) >= 3 and seg[-1] == 'N':
        root = seg[:-1]
        if len(root) >= 2 and root in lex:
            return (root, f"{root}-n")
    return None

def _check_n_x(seg, lex):
    """N-X: Nominal/anticausative prefix n-"""
    if len(seg) >= 3 and seg[0] == 'N':
        root = seg[1:]
        if len(root) >= 2 and root in lex:
            return (root, f"n-{root}")
    return None

def _check_m_x(seg, lex):
    """M-X: Nominal/anticausative prefix m-"""
    if len(seg) >= 3 and seg[0] == 'M':
        root = seg[1:]
        if len(root) >= 2 and root in lex:
            return (root, f"m-{root}")
    return None

def _check_s_x(seg, lex):
    """S-X: Causative prefix s-"""
    if len(seg) >= 3 and seg[0] == 'S':
        root = seg[1:]
        if len(root) >= 2 and root in lex:
            return (root, f"s-{root}")
    return None


# Ordered list: most specific patterns first
MORPHOLOGICAL_PATTERNS = [
    ("T-X-TN",  "Plural feminine circumfix",    _check_t_x_tn),
    ("T-X-T",   "Singular feminine circumfix",   _check_t_x_t),
    ("T-X-N",   "Feminine circumfix",            _check_t_x_n),
    ("T-X",     "Feminine prefix",               _check_t_x),
    ("X-WIN",   "Plural masculine suffix",       _check_x_win),
    ("X-N",     "Plural masculine suffix",       _check_x_n),
    ("N-X",     "Nominal/anticausative prefix",  _check_n_x),
    ("M-X",     "Nominal/anticausative prefix",  _check_m_x),
    ("S-X",     "Causative prefix",              _check_s_x),
]


# ============================================================
# SEGMENT VALIDATION (TWO-TIER)
# ============================================================
# Returns a validation result dict or None if OOV.
#
# Result format:
#   {"segment": str, "tier": 1|2, "root": str,
#    "pattern": str|None, "decomposition": str}

def validate_segment(seg: str, lex: set) -> dict | None:
    """
    Two-tier validation of a single segment.

    Tier 1: Check if segment is a bare root in Lex.
            If yes, return immediately (bare root takes priority).
    Tier 2: Try each morphological pattern in hierarchical order.
            Return on first match.

    Returns validation dict or None (OOV).
    """
    # Tier 1: Bare root
    if seg in lex:
        return {
            "segment": seg,
            "tier": 1,
            "root": seg,
            "pattern": None,
            "decomposition": seg,
        }

    # Tier 2: Morphological patterns (hierarchical order)
    for pattern_name, _desc, check_fn in MORPHOLOGICAL_PATTERNS:
        result = check_fn(seg, lex)
        if result is not None:
            root, decomposition = result
            return {
                "segment": seg,
                "tier": 2,
                "root": root,
                "pattern": pattern_name,
                "decomposition": decomposition,
            }

    # OOV
    return None


def validate_partition(partition: list[str], lex: set) -> list[dict] | None:
    """
    Validate an entire partition. Returns list of validation dicts
    if ALL segments pass, or None if any segment is OOV.
    """
    results = []
    for seg in partition:
        v = validate_segment(seg, lex)
        if v is None:
            return None  # one OOV kills the partition
        results.append(v)
    return results


# ============================================================
# GRAPHEME TOKENIZER
# ============================================================

def tokenize(inscription: str) -> list[str]:
    """Tokenize an inscription string into individual graphemes."""
    result = []
    for ch in inscription.strip():
        if ch in (' ', '\t', '\n', '|', '-'):
            continue
        result.append(ch)
    return result


# ============================================================
# STAGE 1: PARTITION GENERATION
# ============================================================

def generate_partitions(graphemes: list[str]) -> list[list[str]]:
    """Generate all 2^(n-1) partitions via binary boundary encoding."""
    n = len(graphemes)
    if n == 0:
        return []
    if n == 1:
        return [["".join(graphemes)]]

    num_partitions = 1 << (n - 1)
    partitions = []

    for i in range(num_partitions):
        segments = []
        current_segment = graphemes[0]

        for pos in range(1, n):
            if i & (1 << (pos - 1)):
                segments.append(current_segment)
                current_segment = graphemes[pos]
            else:
                current_segment += graphemes[pos]

        segments.append(current_segment)
        partitions.append(segments)

    return partitions


# ============================================================
# STAGE 2: TWO-TIER VALIDATION
# ============================================================

def get_valid_segmentations(partitions, lex):
    """
    Return list of (partition, validation_results) tuples
    where every segment passes two-tier validation.
    """
    valid = []
    for p in partitions:
        results = validate_partition(p, lex)
        if results is not None:
            valid.append((p, results))
    return valid


# ============================================================
# STAGE 3: MONOCONSONANTAL INDEX (MI) RANKING
# ============================================================

def calculate_mi(partition: list[str]) -> int:
    """MI(S) = count of segments with length 1."""
    return sum(1 for seg in partition if len(seg) == 1)


def group_by_mi(valid_segmentations):
    """Group (partition, results) tuples by MI value."""
    groups = {}
    for (p, results) in valid_segmentations:
        mi = calculate_mi(p)
        if mi not in groups:
            groups[mi] = []
        groups[mi].append((p, results))
    return dict(sorted(groups.items()))


# ============================================================
# OUTPUT FORMATTING
# ============================================================

def format_segment_detail(v: dict) -> str:
    """Format a single segment's validation detail."""
    if v["tier"] == 1:
        return f"{v['segment']} [root]"
    else:
        return f"{v['segment']} [{v['pattern']}: {v['decomposition']} → root {v['root']}]"


def format_results(inscription, graphemes, partitions,
                   valid, mi_groups) -> str:
    """Format EMP two-tier results as a clean text listing."""

    n = len(graphemes)
    total_partitions = len(partitions)
    total_valid = len(valid)
    pct_valid = (total_valid / total_partitions * 100) if total_partitions > 0 else 0
    pct_excluded = 100 - pct_valid

    # Count how many segmentations use morphological patterns
    morph_count = sum(
        1 for (_p, results) in valid
        if any(v["tier"] == 2 for v in results)
    )
    root_only_count = total_valid - morph_count

    lines = []
    sep = "=" * 74
    thin = "-" * 74

    lines.append(sep)
    lines.append("EMP ANALYSIS RESULTS — Two-Tier Segmentation (Root + Morphology)")
    lines.append(sep)
    lines.append(f"Inscription:     {inscription}")
    lines.append(f"Graphemes:       {' '.join(graphemes)}")
    lines.append(f"Length:          {n} graphemes")
    lines.append(f"Dictionary:      Hdaddou ({len(LEX)} roots)")
    lines.append(f"Mode:            Two-tier (bare roots + 9 morphological patterns)")
    lines.append(f"Vowel sens.:     Insensitive (Lex is consonantal)")
    lines.append(sep)
    lines.append("")

    # Stage 1
    lines.append("STAGE 1: PARTITION GENERATION")
    lines.append(thin)
    lines.append(f"Total partitions: {total_partitions}  (2^{n-1})")
    lines.append("")

    # Stage 2
    lines.append("STAGE 2: TWO-TIER LEXICAL VALIDATION")
    lines.append(thin)
    lines.append(f"Valid segmentations (CLSS):  {total_valid}  ({pct_valid:.1f}%)")
    lines.append(f"  - Root-only:               {root_only_count}")
    lines.append(f"  - With morphological match: {morph_count}")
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

            for idx, (p, results) in enumerate(segs, 1):
                seg_display = " | ".join(p)
                lines.append(f"  {idx:>4}. {seg_display}")

                # Show decomposition for each segment
                for v in results:
                    detail = format_segment_detail(v)
                    lines.append(f"          • {detail}")

                lines.append("")

    lines.append(sep)
    lines.append("END OF ANALYSIS")
    lines.append(sep)

    return "\n".join(lines)


# ============================================================
# MAIN EXECUTION
# ============================================================

def run_emp(inscription: str) -> str:
    """Execute the full EMP two-tier protocol on an inscription string."""
    graphemes = tokenize(inscription)

    if not graphemes:
        return "ERROR: Empty inscription after tokenization."

    if len(graphemes) > 20:
        print(f"⚠ WARNING: Sequence length {len(graphemes)} will generate "
              f"{2**(len(graphemes)-1):,} partitions. This may take time.")

    # Stage 1
    partitions = generate_partitions(graphemes)

    # Stage 2
    valid = get_valid_segmentations(partitions, LEX)

    # Stage 3
    mi_groups = group_by_mi(valid)

    return format_results(inscription, graphemes, partitions, valid, mi_groups)


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":
    print()
    print("EMP (Exclusion Matrix Protocol) — Two-Tier Segmentation Engine")
    print("=" * 74)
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
