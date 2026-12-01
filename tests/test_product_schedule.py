"""Exercise the actual workflow's slot selection without running or publishing posts."""
import collections
import json
import pathlib
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class ProductScheduleTests(unittest.TestCase):
    def test_ten_slots_have_the_intended_products_and_supported_formats(self):
        workflow = (ROOT / ".github/workflows/post.yml").read_text()
        selection = workflow.split('          PRODUCT=""', 1)[1].split('          PRODUCT_ARG=""', 1)[0]
        pillars = json.loads((ROOT / "knowledge/pillars.json").read_text())["pillars"]
        counts = collections.Counter()
        slots = ("morning", "late-morning", "prep-morning", "midday", "early-afternoon",
                 "afternoon", "early-evening", "evening", "apply-night", "night")
        formats = collections.Counter()
        for slot in slots:
            result = subprocess.run(
                ["bash", "-c", 'SLOT="$1"; PRODUCT=""; FORMAT=auto; VARIANT=auto;\n' + selection
                 + '\nprintf "%s %s" "${PRODUCT:-interview_sarthi}" "$FORMAT"', "schedule-test", slot],
                check=True, capture_output=True, text=True)
            product, fmt = result.stdout.split()
            counts[product] += 1
            formats[fmt] += 1
            if product != "interview_sarthi" and fmt != "joblist":
                self.assertIn(fmt, ("reel", "carousel"))
                self.assertTrue(any(p.get("product") == product and fmt in p["formats"] for p in pillars))
        # 24 Sep 2026: the Windows app is the only one of the three with paying customers,
        # so it holds half the day. The midday slot is one of its four because GA4 shows
        # site traffic peaking between 11:00 and 14:00 IST.
        self.assertEqual(counts, {"interview_sarthi": 4, "prep_sarthi": 3, "apply_sarthi": 3})
        # 1 Oct 2026 (owner): the two Apply carousels became card reels -- carousels averaged 4.6 views,
        # reels about 25. They open on a library clip so the shared Veo budget stays with the other reels.
        self.assertEqual(formats["carousel"], 0)
        self.assertEqual(sum(formats.values()), 10)
        for slot in ('morning', 'early-evening'):
            line = next(line for line in selection.splitlines() if line.strip().startswith(slot + ')'))
            self.assertIn('FORMAT="reel"', line)
            self.assertIn('VEO_OPENING_ENABLED=false', line)
            self.assertIn('PLATFORMS=instagram', line)      # YouTube stays at its proven nine a day
            # Without the series the writer is never told to label sample CV text "Fictional CV", and
            # validate() rejects every ApplySarthi reel that shows one.
            self.assertIn('CONTENT_SERIES=apply_workflow', line)
        # 1 Dec 2026 (owner): no sales clips; a second job list at 20:37; YouTube only on three pinned slots.
        self.assertEqual(formats["sales"], 0)
        self.assertNotIn('FORMAT="sales"', selection)
        self.assertEqual(formats["joblist"], 1)          # apply-night (the 13:37 jobs slot is outside these ten)
        for slot, pins in (("late-morning", "say_this,company_round"), ("midday", "say_this,company_round"),
                           ("night", "prep_pushback")):
            line = next(line for line in selection.splitlines() if line.strip().startswith(slot + ')'))
            self.assertIn("PILLARS=" + pins, line)
            self.assertNotIn("PLATFORMS=", line)        # keeps the default list, which includes YouTube
        for slot in ("morning", "prep-morning", "jobs", "early-afternoon", "afternoon", "early-evening",
                     "evening", "apply-night"):
            line = next(line for line in selection.splitlines() if line.strip().startswith(slot + ')'))
            self.assertIn("PLATFORMS=", line)
            result = subprocess.run(
                ["bash", "-c", 'SLOT="$1"; PRODUCT=""; FORMAT=auto; VARIANT=auto; PLATFORMS=instagram,facebook,youtube,linkedin;\n'
                 + selection + '\nprintf "%s" "$PLATFORMS"', "schedule-test", slot],
                check=True, capture_output=True, text=True)
            self.assertNotIn("youtube", result.stdout, slot)
        for slot in ('prep-morning',):
            line = next(line for line in selection.splitlines() if line.strip().startswith(slot + ')'))
            self.assertNotIn('VEO_OPENING_ENABLED=false', line)
            self.assertNotIn('REEL_START_ON_HOOK=true', line)
        # 2 Nov 2026 (c6c9f2e): the owner closed Google Cloud billing, so no new paid Veo openings; reels reuse the
        # existing opening clips. This line still expected "true" and stopped every post from 3 to 9 Nov 2026
        # (the workflow runs these tests before posting).
        self.assertIn('VEO_OPENING_ENABLED: "false"', workflow)
