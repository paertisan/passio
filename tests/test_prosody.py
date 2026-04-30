import sys
import os

# Add the project root to sys.path to allow importing from utils
sys.path.append(os.getcwd())

from utils.text_parsing.prosody import syllabify, get_stress_index

def test_prosody():
    test_cases = [
        ("sidere", ["si", "de", "re"], 1),        # si-de-re (antepenult stress because de is short)
        ("obtulerunt", ["ob", "tu", "le", "runt"], 2), # ob-tu-le-runt (antepenult stress)
        ("ori", ["o", "ri"], 1),                  # o-ri (dissyllable)
        ("Jesus", ["Je", "sus"], 1),              # Je-sus (dissyllable)
        ("spiritum", ["spi", "ri", "tum"], 1),    # spi-ri-tum (antepenult)
        ("accepisset", ["ac", "ce", "pis", "set"], 3), # ac-ce-pis-set (penult stress because 'pis' is closed)
        ("virumque", ["vi", "rum", "que"], 2),    # vi-rum-que (enclitic stress)
        ("rosaque", ["ro", "sa", "que"], 2),      # ro-sa-que (enclitic stress)
        ("et", ["et"], 1),                        # monosyllable
        ("a", ["a"], 1),                          # monosyllable
        ("laudant", ["lau", "dant"], 1),          # dissyllable
        ("filius", ["fi", "li", "us"], 1),        # fi-li-us (antepenult stress)
    ]

    for word, expected_sylls, expected_stress in test_cases:
        actual_sylls = syllabify(word)
        actual_stress = get_stress_index(actual_sylls)
        
        print(f"Word: {word}")
        print(f"  Expected Syllables: {expected_sylls}, Actual: {actual_sylls}")
        print(f"  Expected Stress: {expected_stress}, Actual: {actual_stress}")
        
        assert actual_sylls == expected_sylls, f"Syllabification failed for {word}"
        assert actual_stress == expected_stress, f"Stress detection failed for {word}"
        print("  PASS")

if __name__ == "__main__":
    try:
        test_prosody()
        print("\nAll prosody tests passed!")
    except AssertionError as e:
        print(f"\nTest failed: {e}")
        sys.exit(1)
