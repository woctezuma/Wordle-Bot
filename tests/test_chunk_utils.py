import unittest

from src.chunk_utils import CHUNK_SIZE, get_num_chunks


class ChunkUtilsTest(unittest.TestCase):
    def test_get_num_chunks_handles_exact_multiples(self):
        assert get_num_chunks([]) == 0
        assert get_num_chunks([None]) == 1
        assert get_num_chunks([None] * CHUNK_SIZE) == 1
        assert get_num_chunks([None] * (CHUNK_SIZE + 1)) == 2


if __name__ == "__main__":
    unittest.main()
