"""
TW3 Bone Age Assessment - 데이터셋 다운로드 유틸리티
====================================================
RSNA Bone Age, Digital Hand Atlas 다운로드를 위한 도우미 스크립트
"""

import subprocess
import sys
from pathlib import Path


def check_kaggle_api():
    """Kaggle API 설치 및 설정 확인"""
    try:
        import kaggle
        print("[OK] Kaggle API installed")
        return True
    except ImportError:
        print("[!] Kaggle API not installed. Run: pip install kaggle")
        return False
    except Exception as e:
        print(f"[!] Kaggle API error: {e}")
        print("    Make sure ~/.kaggle/kaggle.json exists with your API credentials")
        print("    Get your API key from: https://www.kaggle.com/settings -> API -> Create New Token")
        return False


def download_rsna_bone_age(output_dir="data/rsna_bone_age"):
    """
    RSNA Pediatric Bone Age Challenge 데이터셋 다운로드
    - 14,236 hand X-ray images
    - Labels: bone age (months), sex
    - ~10 GB total
    """
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("RSNA Bone Age Dataset Download")
    print("=" * 60)
    print(f"Output: {output_path.absolute()}")
    print("Size: ~10 GB")
    print()

    if not check_kaggle_api():
        print("\n[Manual Download]")
        print("Visit: https://www.kaggle.com/datasets/kmader/rsna-bone-age")
        print("Or:    https://www.kaggle.com/datasets/ipythonx/rsna-bone-age  (with ROI annotations)")
        return

    cmd = [
        sys.executable, "-m", "kaggle", "datasets", "download",
        "-d", "kmader/rsna-bone-age",
        "-p", str(output_path),
        "--unzip"
    ]
    print(f"Running: {' '.join(cmd)}")
    subprocess.run(cmd)
    print(f"\nDone! Files saved to: {output_path.absolute()}")


def download_rsna_with_rois(output_dir="data/rsna_bone_age_rois"):
    """
    RSNA Bone Age + Anatomical ROIs 다운로드
    - 13개 뼈 ROI annotation 포함 버전
    """
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("RSNA Bone Age + ROI Annotations Download")
    print("=" * 60)

    if not check_kaggle_api():
        print("\n[Manual Download]")
        print("Visit: https://www.kaggle.com/datasets/ipythonx/rsna-bone-age")
        return

    cmd = [
        sys.executable, "-m", "kaggle", "datasets", "download",
        "-d", "ipythonx/rsna-bone-age",
        "-p", str(output_path),
        "--unzip"
    ]
    print(f"Running: {' '.join(cmd)}")
    subprocess.run(cmd)
    print(f"\nDone! Files saved to: {output_path.absolute()}")


def download_digital_hand_atlas(output_dir="data/digital_hand_atlas"):
    """
    Digital Hand Atlas (DHA) 다운로드
    - 1,390 hand X-ray images
    - Multi-ethnic (Caucasian, Asian, African-American, Hispanic)
    - Age: 1-18 years
    """
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("Digital Hand Atlas (DHA) Download")
    print("=" * 60)
    print(f"Output: {output_path.absolute()}")
    print()
    print("Option 1: Use GitHub downloader")
    print("  git clone https://github.com/razorx89/digital-hand-atlas-downloader.git")
    print("  cd digital-hand-atlas-downloader")
    print("  pip install -r requirements.txt")
    print("  python download.py")
    print()
    print("Option 2: Direct download from USC IPILAB")
    print("  Visit: https://ipilab.usc.edu/computer-aided-bone-age-assessment-of-children-using-a-digital-hand-atlas-2/")
    print()


def print_dataset_summary():
    """사용 가능한 데이터셋 요약"""
    print()
    print("=" * 70)
    print("  TW3 Bone Age Assessment - Available Datasets")
    print("=" * 70)
    print()
    print("  #  Dataset                   Images   Labels        Size")
    print("  -  -------                   ------   ------        ----")
    print("  1  RSNA Bone Age             14,236   GP bone age   ~10 GB")
    print("  2  RSNA Bone Age + ROIs      14,236   GP + 13 ROIs  ~10 GB")
    print("  3  Digital Hand Atlas          1,390   Expert bone   ~7 GB")
    print()
    print("  Notes:")
    print("  - RSNA uses GP (Greulich-Pyle) labels, not TW3")
    print("  - For TW3-specific labels, manual annotation is needed")
    print("  - The ROI version (#2) includes bounding boxes for TW3 bones")
    print()


if __name__ == "__main__":
    print_dataset_summary()

    print("Which dataset to download?")
    print("  1. RSNA Bone Age (basic)")
    print("  2. RSNA Bone Age + ROI annotations (recommended for TW3)")
    print("  3. Digital Hand Atlas")
    print("  4. All")
    print()

    choice = input("Enter choice (1-4): ").strip()

    if choice == "1":
        download_rsna_bone_age()
    elif choice == "2":
        download_rsna_with_rois()
    elif choice == "3":
        download_digital_hand_atlas()
    elif choice == "4":
        download_rsna_bone_age()
        download_rsna_with_rois()
        download_digital_hand_atlas()
    else:
        print("Invalid choice")
