from io import StringIO
from unittest import TestCase
from unittest.mock import Mock

from sphinx_idl.auto import IDLAutoFile, IDLAutoPath


class PrivateDocumentationTest(TestCase):
    def test_private_marker_excludes_only_the_marked_objects(self):
        source = """; Public function mentioning :meta private: in prose.
function visible, x
;+
; Internal function.
; :meta private:
;-
function hidden, x
;:meta private:
pro hidden_pro, x
; Public procedure.
pro visible_pro, x
"""
        for directive in (IDLAutoFile, IDLAutoPath):
            with self.subTest(directive=directive):
                instance = directive("idl", [], {}, [], 1, 0, "", Mock(), Mock())
                objects = instance.get_idl_objects(StringIO(source))
                self.assertEqual([obj.name for obj in objects], ["visible", "visible_pro"])
