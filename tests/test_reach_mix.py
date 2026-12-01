"""The 1 Dec 2026 mix (owner): reels instead of sales clips, two job lists a day, YouTube on three pinned
slots, shorter reels, question hooks, and Instagram watch time measured."""
import collections
import copy
import datetime as dt
import os
import unittest
from types import SimpleNamespace
from unittest import mock

from agent import feedback, joblist, strategy
from agent.config import SAMPLES, load_json, schedule
from agent.copywriter import narration_budget, validate

IST = dt.timezone(dt.timedelta(hours=5, minutes=30))


class FakeHistory:
    def __init__(self, posts=()):
        self.posts = list(posts)

    def pillar_counts(self, n=12):
        return collections.Counter()

    def summary_for_prompt(self, n=40, product_id=None):
        return "nothing yet"


class JobListRepeats(unittest.TestCase):
    TODAY = dt.date(2026, 11, 30)

    def test_a_list_posted_by_an_apply_fallback_is_not_posted_again(self):
        # 30 Nov 2026: "105 new Accounting jobs in Bengaluru" went out at 18:29 (an Apply slot's fallback,
        # series apply_workflow), again at 20:45 and again the next night, because only job_list counted.
        lists = [{"id": "skill:accounting@bengaluru", "where": "Bengaluru", "new_7d": 105},
                 {"id": "skill:sql@bengaluru", "where": "Bengaluru", "new_7d": 90}]
        fallback = {"series": "apply_workflow", "pillar": "jobs", "topic": "skill:accounting@bengaluru",
                    "date": "2026-11-30 18:29 IST"}
        chosen = joblist.choose(lists, FakeHistory([fallback]), self.TODAY)
        self.assertEqual(chosen["id"], "skill:sql@bengaluru")

    def test_posted_today_counts_every_slot(self):
        posts = [{"pillar": "jobs", "date": "2026-11-30 09:11 IST", "series": "apply_workflow"},
                 {"pillar": "jobs", "date": "2026-11-30 13:39 IST", "series": "job_list"},
                 {"pillar": "jobs", "date": "2026-11-29 20:45 IST", "series": "job_list"},
                 {"pillar": "apply_match", "date": "2026-11-30 18:29 IST"}]
        self.assertEqual(joblist.posted_today(FakeHistory(posts), self.TODAY), 2)
        self.assertEqual(joblist.DAILY_LISTS, 2)


class PinnedPillars(unittest.TestCase):
    def plan(self, reply, product_id, env):
        llm = mock.Mock(json=mock.Mock(return_value=reply))
        with mock.patch.dict(os.environ, env), mock.patch.object(strategy, "context_pack", return_value=""):
            return strategy.plan_post(llm, FakeHistory(), "reel", "english", product_id=product_id, market="india"), llm

    def test_a_pinned_slot_only_offers_its_pillars(self):
        plan, llm = self.plan({"pillar": "prep_report", "topic": "t"}, "prep_sarthi", {"PILLARS": "prep_pushback"})
        self.assertEqual(plan["pillar"], "prep_pushback")
        prompt = llm.json.call_args[0][1]
        self.assertIn("Pillars that allow this format: prep_pushback.", prompt)

    def test_retired_pillars_are_never_offered(self):
        plan, llm = self.plan({"pillar": "feature_demo", "topic": "t"}, "interview_sarthi", {"PILLARS": ""})
        self.assertNotEqual(plan["pillar"], "feature_demo")
        offered = llm.json.call_args[0][1].split("Pillars that allow this format: ", 1)[1].split(".", 1)[0]
        self.assertNotIn("feature_demo", offered)
        self.assertNotIn("hinglish_confidence", offered)
        self.assertIn("say_this", offered)

    def test_unknown_pins_fall_back_to_the_product_s_pillars(self):
        plan, _ = self.plan({"pillar": "apply_match", "topic": "t"}, "apply_sarthi", {"PILLARS": "nope"})
        self.assertEqual(plan["pillar"], "apply_match")


class ShorterReels(unittest.TestCase):
    def test_budget_and_cap_aim_at_about_twenty_seconds(self):
        lo, hi = narration_budget("english")
        self.assertLessEqual(hi / 1.95 + 4, 22)          # two words a second plus the opening clip
        self.assertLessEqual(schedule()["reel"]["max_seconds"], 26)
        self.assertEqual(set(schedule()["weekday_format"].values()), {"reel"})

    def test_a_job_list_is_about_twenty_seconds_of_speech(self):
        words = sum(len(s["narration"].split()) for s in joblist.content_for(joblist.SAMPLE)["slides"])
        self.assertLessEqual(words / 1.95, 22)


class QuestionHooks(unittest.TestCase):
    def test_a_pov_hook_is_sent_back(self):
        content = load_json(SAMPLES / "sample_reel.json")
        pov = copy.deepcopy(content)
        pov["hook"] = "POV: the hard question lands and Interview Sarthi keeps you calm"
        _, problems = validate(pov, "reel")
        self.assertTrue(any("POV" in p for p in problems), problems)
        _, clean = validate(copy.deepcopy(content), "reel")
        self.assertFalse(any("POV" in p for p in clean), clean)


class InstagramWatchTime(unittest.TestCase):
    NOW = dt.datetime(2026, 12, 3, 12, 0, tzinfo=IST)

    def refresh(self, meta):
        post = {"date": (self.NOW - dt.timedelta(hours=50)).strftime("%Y-%m-%d %H:%M IST"),
                "posted": {"instagram": {"id": "ig1"}}}
        s = SimpleNamespace(has_meta=True, has_instagram=True, has_youtube=False, platforms=["instagram"],
                            meta_page_id="page", meta_page_token="t", ig_user_id="u", graph_version="v23.0")
        saved = {}
        with mock.patch.object(feedback, "History", return_value=SimpleNamespace(recent=lambda n: [post])), \
                mock.patch.object(feedback, "load_json", side_effect=FileNotFoundError), \
                mock.patch.object(feedback, "save_json", side_effect=lambda path, data: saved.update(data)), \
                mock.patch.object(feedback, "now_ist", return_value=self.NOW), \
                mock.patch("agent.publish.meta.Meta", return_value=meta):
            feedback.refresh(s)
        return saved

    def test_watch_time_is_stored_in_seconds(self):
        def get(path, **kw):
            if path == "ig1":
                return {"like_count": 1, "comments_count": 0}
            if "ig_reels_avg_watch_time" in kw.get("metric", ""):
                return {"data": [{"name": "ig_reels_avg_watch_time", "values": [{"value": 6400}]},
                                 {"name": "ig_reels_video_view_total_time", "values": [{"value": 640000}]}]}
            return {"data": [{"name": "views", "values": [{"value": 100}]}]}
        rec = self.refresh(mock.Mock(get=mock.Mock(side_effect=get)))["posts"]["instagram:ig1"]
        self.assertEqual((rec["views"], rec["avg_watch_seconds"], rec["total_watch_seconds"]), (100, 6.4, 640.0))
        self.assertEqual(rec["snapshots"]["48h"]["avg_watch_seconds"], 6.4)

    def test_a_watch_time_refusal_keeps_the_views(self):
        def get(path, **kw):
            if path == "ig1":
                return {"like_count": 1, "comments_count": 0}
            if "ig_reels_avg_watch_time" in kw.get("metric", ""):
                raise RuntimeError("metric not supported")
            return {"data": [{"name": "views", "values": [{"value": 100}]}]}
        data = self.refresh(mock.Mock(get=mock.Mock(side_effect=get)))
        self.assertEqual(data["posts"]["instagram:ig1"]["views"], 100)
        self.assertNotIn("avg_watch_seconds", data["posts"]["instagram:ig1"])
        self.assertEqual(data["unavailable"], {"instagram_watch_time": "RuntimeError"})


if __name__ == "__main__":
    unittest.main()
