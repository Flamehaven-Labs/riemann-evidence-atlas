from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import unittest

from tools.verify_landau_tail import ReceiptMismatch, require_receipt_match
from tools.verify_lean_match import semantic_digest
from window_kernel import run_cases, verify_saved_report


ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / "docs" / "evidence" / "baseline"
HISTORICAL_SHA256 = "fc7ab07321c299d2f0adf921e07d8e3ecf0494b8da5e0f73ee14009bba8ae96b"


class ReplayTests(unittest.TestCase):
    def test_reflected_branch_receipts_bind_to_sources_and_strict_bounds(self):
        def source_digest(name):
            return hashlib.sha256((ROOT / "tools" / name).read_bytes()).hexdigest()

        def decimal_ball(text):
            midpoint, radius = text.removeprefix("[").removesuffix("]").split(" +/- ")
            return Fraction(midpoint), Fraction(radius)

        evidence = ROOT / "docs" / "masullo"
        energy_name = "s-local-projection-energy"
        energy_digest = source_digest("s_local_projection_energy.py")
        for suffix, parameters, threshold in (
            ("", (128, 192, 1), Fraction("1.24")),
            ("-160", (160, 256, 2), Fraction("1.41")),
        ):
            with self.subTest(precision=parameters[0]):
                raw = (evidence / f"{energy_name}{suffix}.json").read_bytes()
                energy = json.loads(raw)
                self.assertEqual(energy["source_sha256"], energy_digest)
                self.assertEqual(energy["python_flint_version"], "0.9.0")
                self.assertEqual(
                    tuple(energy[key] for key in ("precision_bits", "cutoff", "subdivisions")),
                    parameters,
                )
                midpoint, radius = decimal_ball(energy["normalized_projection_energy_lower"])
                self.assertGreater(midpoint - radius, threshold)

        factors = json.loads((evidence / "s-local-reflected-factors.json").read_bytes())
        factors_digest = source_digest("s_local_reflected_factors.py")
        self.assertEqual(factors["source_sha256"], factors_digest)
        self.assertEqual(factors["zero_reproducer_sha256"], energy_digest)
        for field, threshold in (
            ("reflected_zeta_abs_lower", Fraction("0.179")),
            ("mellin_multiplier_abs_lower", Fraction("3.25")),
        ):
            midpoint, radius = decimal_ball(factors[field])
            self.assertGreater(midpoint - radius, threshold)

        pairing = json.loads((evidence / "s-local-reflected-pairing.json").read_bytes())
        refined = (evidence / f"{energy_name}-160.json").read_bytes()
        self.assertEqual(pairing["source_sha256"], source_digest("s_local_reflected_pairing.py"))
        self.assertEqual(pairing["energy_source_sha256"], energy_digest)
        self.assertEqual(pairing["transition_source_sha256"], factors_digest)
        self.assertEqual(pairing["energy_receipt_sha256"], hashlib.sha256(refined).hexdigest())
        midpoint, radius = decimal_ball(pairing["raw_real_pairing_upper"])
        self.assertLess(midpoint + radius, Fraction("-0.041"))
        self.assertEqual(pairing["logarithmic_order_with_nonzero_factors"], 1)

        branch = json.loads((evidence / "s-local-remainder-branch.json").read_bytes())
        self.assertEqual(branch["source_sha256"], source_digest("s_local_remainder_branch.py"))
        self.assertEqual(branch["projection_reproducer_sha256"], energy_digest)
        self.assertEqual(branch["python_flint_version"], "0.9.0")
        for field, threshold in (
            ("reflected_zeta_abs_lower", Fraction("0.245")),
            ("normalized_projection_energy_lower", Fraction("0.75")),
        ):
            midpoint, radius = decimal_ball(branch[field])
            self.assertGreater(midpoint - radius, threshold)

        window = json.loads((evidence / "s-local-zeta-window.json").read_bytes())
        self.assertEqual(window["source_sha256"], source_digest("s_local_zeta_window.py"))
        self.assertEqual(window["python_flint_version"], "0.9.0")
        self.assertEqual(window["rectangle_re_min_re_max_im_min_im_max"], [-1, 2, -20, 20])
        self.assertEqual(window["zeros_counted_with_multiplicity"], 2)
        midpoint, radius = decimal_ball(window["winding_enclosure"])
        self.assertGreater(midpoint - radius, Fraction(3, 2))
        self.assertLess(midpoint + radius, Fraction(5, 2))

    def test_standalone_matches_colab_inputs_endpoints_and_decisions(self):
        raw = (BASELINE / "window-results.json").read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), HISTORICAL_SHA256)
        historical = json.loads(raw)
        current = run_cases()
        self.assertEqual(len(current), 10)
        self.assertEqual(current.keys(), historical.keys())
        for name, report in current.items():
            with self.subTest(name=name):
                for field in ("inputs", "details", "status", "claim_authority", "claim_status"):
                    self.assertEqual(report[field], historical[name][field])

    def test_current_report_replays(self):
        self.assertTrue(verify_saved_report((BASELINE / "window-results-v2.json").read_bytes()))

    def test_lean_tail_caps_bind_to_replayed_input_and_endpoints(self):
        source = (ROOT / "tests/lean/E2ATailCapCertificate.lean").read_text(encoding="utf-8")
        p3 = (ROOT / "tests/lean/E2ALandauTailRational.lean").read_text(encoding="utf-8")
        reports = run_cases()
        model = {"component": "outside_window", "k": 3, "rate": "3", "a": "1", "b": "3",
                 "precision_bits": 128}
        for case, status, cap, lean_cap in (
            ("landau_tail_valid_cap", "PASS", "1/200", "acceptedCap"),
            ("landau_tail_violated_cap", "FAIL", "1/300", "rejectedCap"),
        ):
            with self.subTest(case=case):
                report = reports[case]
                raw = json.dumps({**model, "cap": cap}, sort_keys=True).encode("utf-8")
                self.assertEqual(report["inputs"]["window"]["sha256"], hashlib.sha256(raw).hexdigest())
                self.assertEqual(report["status"], status)
                self.assertEqual(report["details"]["fractional_bits"], model["precision_bits"])
                for name, expected in (("lower", report["details"]["lower"]),
                                       ("upper", report["details"]["upper"]),
                                       (lean_cap, cap)):
                    literals = re.findall(rf"^def {name} : Rat := (\d+) / ([1-9]\d*)$", source, re.M)
                    self.assertEqual(len(literals), 1, name)
                    numerator, denominator = map(int, literals[0])
                    self.assertEqual(Fraction(numerator, denominator), Fraction(expected), name)
                    if name in ("lower", "upper"):
                        checks = re.findall(
                            rf"^\s+tail{name.title()} = (\d+) / ([1-9]\d*)", p3, re.M,
                        )
                        self.assertEqual(len(checks), 1, name)
                        self.assertEqual(Fraction(*map(int, checks[0])), Fraction(expected), name)

    def test_report_with_missing_case_is_rejected(self):
        report = run_cases()
        del report["precision_exhausted"]
        self.assertFalse(verify_saved_report(json.dumps(report).encode()))

    def test_changed_interval_is_rejected(self):
        report = run_cases()
        report["landau_tail_valid_cap"]["details"]["lower"] = "0"
        self.assertFalse(verify_saved_report(json.dumps(report).encode()))

    def test_duplicate_key_report_is_rejected(self):
        self.assertFalse(verify_saved_report(b'{"case":0,"case":1}'))

    def test_changed_precision_type_is_rejected(self):
        report = run_cases()
        report["landau_tail_valid_cap"]["details"]["fractional_bits"] = 128.0
        self.assertFalse(verify_saved_report(json.dumps(report).encode()))

    def test_lean_receipts_bind_to_tracked_sources(self):
        def load(path):
            return json.loads((ROOT / path).read_bytes())

        def check(path, expected):
            with self.subTest(path=path):
                self.assertEqual(hashlib.sha256((ROOT / path).read_bytes()).hexdigest(), expected)

        helper = "docs/rh-lean-helper-match-v2.json"
        for path in ("docs/rh-lean-fixture-match-v2.json", helper):
            receipt = load(path)
            semantic = receipt["semantic"]
            self.assertEqual(semantic_digest(semantic), receipt["semantic_sha256"])
            check("tests/lean/ChoiceDependenceFixture.lean", semantic["fixture_source_sha256"])
            check("tools/ProofCatalog.lean", semantic["catalog_sha256"])

        frontier = load("docs/rh-mathlib-frontier-match.json")
        check("tools/ProofCatalog.lean", frontier["extractor_sha256"])
        check(helper, frontier["seed_report_sha256"])

        projected_path = "docs/evidence/projected-kernel-colab-fixed.json"
        projected = load(projected_path)
        check(projected_path, "33030993f424d8829ba91dc338b0f6a42bcac73d972ea78dc5652c08942e3e8e")
        check("docs/evidence/AtlasRealProjectedKernel.lean", projected["source_sha256"])
        self.assertEqual(projected["compiler_exit"], 0)

        landau = load("docs/landau-tail-lean-replay.json")
        for section, module in (("endpoints", "E2ATailEndpointAlgebra"),
                                ("rational", "E2ALandauTailRational"),
                                ("real", "E2ALandauTailReal")):
            check(f"tests/lean/{module}.lean", landau[section]["sha256"])
        lock = "formal/landau/lake-manifest.json"
        check(lock, landau["real"]["dependency_lock_sha256"])
        self.assertEqual((ROOT / "formal/landau/lean-toolchain").read_bytes(),
                         (ROOT / "lean-toolchain").read_bytes())
        mathlib = next(row["rev"] for row in load(lock)["packages"] if row["name"] == "mathlib")
        self.assertEqual(mathlib, frontier["mathlib_commit"])
        self.assertEqual(mathlib, landau["real"]["mathlib_commit"])
        colab = "docs/landau-tail-colab-replay.json"
        check(colab, "45fb8d94c5969278472f0c9b828d21dd7f97db81edf7ab898e989fed8cbd975e")
        require_receipt_match(load(colab), landau)

        for target, module in (
            ("adelic-quotient", "E2AAdelicQuotient"),
            ("biorthogonal-gap", "E2ABiorthogonalGap"),
            ("fixed-character-trace", "E2AFixedCharacterTrace"),
            ("geometric-trace-test", "E2AGeometricTraceTest"),
            ("global-character-trace", "E2AGlobalCharacterTrace"),
            ("mode-confluence", "E2AModeConfluence"),
            ("positive-strip-gram", "E2APositiveStripGram"),
            ("resolvent-hilbert-schmidt", "E2AResolventHilbertSchmidt"),
            ("s-local-cutoff-schedule", "E2ASLocalCutoffSchedule"),
            ("s-local-quotient-core", "E2ASLocalQuotientCore"),
            ("s-local-trace-split", "E2ASLocalTraceSplit"),
            ("two-zero-block", "E2ATwoZeroBlock"),
        ):
            with self.subTest(target=target):
                windows = load(f"docs/masullo/{target}-windows-replay.json")
                colab = load(f"docs/masullo/{target}-colab-replay.json")
                require_receipt_match(windows, colab)
                check(lock, windows["dependency_lock_sha256"])
                check(f"tests/lean/{module}.lean", windows["source_sha256"])

        confluence = load("docs/masullo/mode-confluence-windows-replay.json")
        check("tests/lean/E2APositiveStripGram.lean", confluence["base_proof_sha256"])

        mellin = load("docs/masullo/mellin-translation-windows-replay.json")
        require_receipt_match(mellin, load("docs/masullo/mellin-translation-colab-replay.json"))
        check(lock, mellin["dependency_lock_sha256"])
        for module in ("E2AMellinTranslation", "E2AModeConfluence", "E2APositiveStripGram"):
            filename = f"{module}.lean"
            check(f"tests/lean/{filename}", mellin["source_sha256"][filename])

        first_harmonic = load("docs/masullo/s-local-first-harmonic-windows-lean-replay.json")
        require_receipt_match(first_harmonic, load("docs/masullo/s-local-first-harmonic-colab-lean-replay.json"))
        check(lock, first_harmonic["dependency_lock_sha256"])
        check("tests/lean/E2AFirstHarmonicAudit.lean", first_harmonic["source_sha256"])

        bridge = load("docs/masullo/dirichlet-exterior-bridge-replay.json")
        check(lock, bridge["dependency_lock_sha256"])
        check("tests/lean/E2ADirichletExteriorBridge.lean", bridge["bridge_sha256"])

    def test_landau_receipt_replay_allows_host_variance_only(self):
        raw = (ROOT / "docs/landau-tail-lean-replay.json").read_bytes()
        expected = json.loads(raw)
        actual = json.loads(raw)
        actual["lean_version"] = actual["lean_version"].replace("x86_64-w64-windows-gnu", "x86_64-unknown-linux-gnu")
        self.assertNotEqual(actual["lean_version"], expected["lean_version"])
        require_receipt_match(actual, expected)
        actual["real"]["axioms"]["tail_mass_caps"].append("sorryAx")
        with self.assertRaisesRegex(ReceiptMismatch, "proof evidence"):
            require_receipt_match(actual, expected)
        actual = json.loads(raw)
        actual["real"] = {"status": "NOT_RUN"}
        with self.assertRaisesRegex(ReceiptMismatch, "proof evidence"):
            require_receipt_match(actual, expected)
        actual["lean_version"] = actual["lean_version"].replace("4.33.1", "4.33.0")
        with self.assertRaisesRegex(ReceiptMismatch, "toolchain"):
            require_receipt_match(actual, expected)

    def test_standalone_receipt_pins(self):
        receipt = json.loads((ROOT / "docs/standalone-replay.json").read_bytes())
        # The original receipt keeps the paths recorded at the time of execution.
        relocated = {
            "RH_Window.ipynb": ROOT / "colab/RH_Window.ipynb",
            "window-results.json": BASELINE / "window-results.json",
            "window-results-v2.json": BASELINE / "window-results-v2.json",
            "lean-archive-manifest.json": ROOT / "docs/evidence/source-index/lean-archive-manifest.json",
            "rh-proof-trace.json": ROOT / "docs/evidence/source-index/rh-proof-trace.json",
        }
        for filename, expected in receipt["sha256"].items():
            with self.subTest(file=filename):
                path = relocated.get(filename, ROOT / filename)
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), expected)
