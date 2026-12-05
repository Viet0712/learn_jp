"""Check the generated companion course and its lesson references."""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from build_course import build_course
from course_kanji import add_course_kanji


class CourseTest(unittest.TestCase):
    def test_course_integrity_and_sequence(self):
        lessons, items = build_course()
        self.assertEqual(len(lessons), 25)
        by_id = {item['id']: item for item in items}
        self.assertEqual(len(by_id), len(items))
        for number, lesson in enumerate(lessons, 1):
            self.assertEqual(lesson['lessonNumber'], number)
            self.assertEqual(lesson['reference']['lesson'], number)
            self.assertEqual(lesson['reference']['edition'], 2)
            self.assertEqual(len(lesson['itemIds']), len(set(lesson['itemIds'])))
            words = [by_id[id] for id in lesson['itemIds'] if by_id[id]['category']=='vocabulary']
            examples = [by_id[id] for id in lesson['itemIds'] if by_id[id]['category']=='sentences']
            self.assertEqual(len(words), 20)
            self.assertEqual(len(examples), 2)
            for item in words + examples:
                self.assertTrue(item['japanese']['text'])
                self.assertTrue(item['japanese']['kana'])
                self.assertTrue(item['meaning']['vi'])
                self.assertTrue(item['meaning']['en'])
            self.assertGreaterEqual(len(lesson['dialogue']), 2)
            self.assertTrue(lesson['listening']['answer']['vi'])
        anchors = {14:'Vて', 17:'Vない', 18:'ことができます', 19:'Vた', 20:'普通形', 21:'と思います', 22:'普通形 + 名詞', 23:'とき', 24:'Vてあげる', 25:'ら'}
        for number, pattern in anchors.items():
            self.assertIn(pattern, ' '.join(r['pattern'] for r in lessons[number-1]['rules']))
        # Old IDs remain available for saved question progress. Revised course
        # completion has new IDs so an old short lesson is not marked complete.
        self.assertIn('course-01-word-01', by_id)
        self.assertNotIn('course-01', [l['id'] for l in lessons])
        bundle = dict(courseLessons=lessons, items=items)
        add_course_kanji(bundle)
        by_id = {item['id']: item for item in items}
        for lesson in lessons:
            self.assertEqual(len(lesson['kanji']), 4)
            for k in lesson['kanji']:
                self.assertIn(k['itemId'], by_id)
                self.assertTrue(k['on'] or k['kun'])
                self.assertTrue(k['exampleIds'])
                for id in k['exampleIds']:
                    self.assertIn(id, lesson['itemIds'])
                    self.assertIn(k['character'], by_id[id]['japanese']['text'])
        generated = json.loads((Path(__file__).resolve().parents[1]/'data'/'N5.json').read_text())
        self.assertEqual(generated['courseLessons'], lessons)
        stored = {item['id']: item for item in generated['items']}
        for item in items:
            self.assertEqual(stored[item['id']], item)


if __name__ == '__main__':
    unittest.main()
