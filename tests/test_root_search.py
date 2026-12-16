#
# Copyright (c) nexB Inc. and others. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
#

import os
import tempfile
import unittest

from container_inspector.rootfs import find_root


class TestRootSearch(unittest.TestCase):
    def test_deep_branch_does_not_hide_shallow_sibling(self):
        def walker(root):
            return [
                (root, ["noise", "image"], []),
                (os.path.join(root, "noise"), ["deep"], []),
                (os.path.join(root, "noise", "deep"), [], []),
                (os.path.join(root, "image"), ["etc", "usr"], []),
            ]

        self.assertEqual(find_root("root", max_depth=1, walker=walker), "root/image")

    def test_root_beyond_limit_is_not_selected(self):
        with tempfile.TemporaryDirectory() as root:
            image = os.path.join(root, "nested", "image")
            os.makedirs(os.path.join(image, "etc"))
            os.makedirs(os.path.join(image, "usr"))
            self.assertIsNone(find_root(root, max_depth=1))
            self.assertEqual(find_root(root, max_depth=2), image)
            self.assertEqual(find_root(root, max_depth=0), image)
