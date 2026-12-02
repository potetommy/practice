# config.py

import os

# --- パス設定（相対参照） ---
SAVE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(SAVE_DIR, 'ダーツモデル', 'my_inference_results',
                          'content', 'runs', 'detect', 'train', 'weights', 'best.pt')

WARP_MATRIX_PATH    = os.path.join(SAVE_DIR, 'warp_matrix.npy')
WARPED_PREVIEW_PATH = os.path.join(SAVE_DIR, 'warped_preview.jpg')
CENTER_RADIUS_PATH  = os.path.join(SAVE_DIR, 'center_radius.npy')

# ★追加：4点座標の保存パス（クロップ範囲計算用）
BOARD_POINTS_PATH = os.path.join(SAVE_DIR, 'board_points.npy')

# --- カメラ設定 ---
CAMERA_INDEX = 0

# --- YOLO設定 ---
CONF_THRESHOLD = 0.3

# --- ダーツボードの物理的な寸法設定 (ピクセル単位) ---
WARP_SIZE         = 500
BOARD_CENTER      = (WARP_SIZE // 2, WARP_SIZE // 2)
BULL_RADIUS       = 15
OUTER_BULL_RADIUS = 30
TRIPLE_INNER      = 165
TRIPLE_OUTER      = 185
DOUBLE_INNER      = 250
DOUBLE_OUTER      = 270

# --- スコア設定 ---
SECTOR_SCORES = [20, 1, 18, 4, 13, 6, 10, 15, 2, 17,
                 3, 19, 7, 16, 8, 11, 14, 9, 12, 5]