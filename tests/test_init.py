#
# Copyright (c) nexB Inc. and others. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
#

import unittest

from container_inspector import is_image_or_layer_id


class TestImageOrLayerId(unittest.TestCase):
    def test_valid_ids(self):
        for value in ("a" * 64, "ABCDEF0123456789" * 4, "0123456789abcdef" * 4):
            with self.subTest(value=value):
                self.assertTrue(is_image_or_layer_id(value))

    def test_invalid_ids(self):
        for value in ("", "a" * 63, "a" * 65, "g" * 64, "sha256:" + "a" * 64):
            with self.subTest(value=value):
                self.assertFalse(is_image_or_layer_id(value))
