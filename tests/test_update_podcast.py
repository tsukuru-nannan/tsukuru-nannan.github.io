import unittest

from scripts.update_podcast import feed_request_url


class FeedRequestUrlTest(unittest.TestCase):
    def test_appends_cache_buster_without_existing_query(self):
        url = feed_request_url("https://anchor.fm/s/106c91948/podcast/rss", now=1700000000)
        self.assertEqual(url, "https://anchor.fm/s/106c91948/podcast/rss?_=1700000000")

    def test_appends_cache_buster_to_existing_query_and_keeps_fragment(self):
        url = feed_request_url("https://example.com/rss?source=site&lang=ja#top", now=1700000000.9)
        self.assertEqual(url, "https://example.com/rss?source=site&lang=ja&_=1700000000#top")


if __name__ == "__main__":
    unittest.main()
