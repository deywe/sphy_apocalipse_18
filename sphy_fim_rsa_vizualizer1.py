"""
SPHY Audit Viewer: Cinematic Video Recording Version
Author: Deywe Okabe
Reality OS - 2026
"""

import pandas as pd
import hashlib
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Button
import os

def validated_viewer_with_controls(filename="sphy_audit_data.parquet"):
    if not os.path.exists(filename):
        print(f"Error: Dataset '{filename}' not found. Run the generator first.")
        return

    # Load the Parquet dataset
    df = pd.read_parquet(filename)
    
    # Setup Figure and Background
    fig, ax1 = plt.subplots(figsize=(12, 8))
    plt.subplots_adjust(bottom=0.2) 
    ax2 = ax1.twinx()
    
    fig.patch.set_facecolor('#0a0a0a') # Deep black background
    ax1.set_facecolor('#0a0a0a')
    ax2.set_facecolor('#0a0a0a')

    # Subtle grid for frame depth
    ax1.grid(True, color='#333333', linestyle='--', linewidth=0.5, alpha=0.2)

    # Remove spines to make the chart "float" like a holographic mask
    for ax in [ax1, ax2]:
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.tick_params(colors='#444444', labelsize=8)

    # Initialize Lines
    line1, = ax1.plot([], [], color='cyan', lw=3, label="Reality (Audited)")
    line2, = ax2.plot([], [], color='magenta', linestyle='--', lw=2, label="Vital Energy Drain", alpha=0.6)
    
    # UI Text Elements
    status_text = ax1.text(0.02, 0.95, 'STATUS: STANDBY - READY TO AUDIT', 
                           transform=ax1.transAxes, fontweight='bold', fontsize=12, color='white')
    
    rsa_text = ax1.text(0.02, 0.88, 'RSA STATUS: WAITING...', 
                        transform=ax1.transAxes, color='yellow', fontsize=14,
                        bbox=dict(facecolor='black', alpha=0.7, edgecolor='#333333'))
    
    # Set Axis Limits
    ax1.set_xlim(0, len(df))
    ax1.set_ylim(0.985, 1.005)
    ax2.set_ylim(0, df['vital_energy'].max() + 10)

    # Animation Control Class
    class Control:
        def __init__(self):
            self.ani_running = False
            self.current_frame = 0

    ctrl = Control()

    def update(n):
        if not ctrl.ani_running:
            return line1, line2, status_text, rsa_text
        
        ctrl.current_frame = n
        row = df.iloc[n]
        
        # SHA-256 REAL-TIME RE-VALIDATION
        # Recreating the exact string used during generation
        check_content = f"frame_{int(row['frame'])}_{row['reality_value']}_{row['vital_energy']}_{row['rsa_message']}"
        calculated_hash = hashlib.sha256(check_content.encode()).hexdigest()
        
        if calculated_hash == row['sha256_audit']:
            status_text.set_text(f"FRAME {n}: SHA-256 VALID [AUTHENTIC DATA]")
            status_text.set_color('lime')
            rsa_text.set_text(row['rsa_message'])
        else:
            status_text.set_text(f"FRAME {n}: INTEGRITY BREACH! [DATA TAMPERED]")
            status_text.set_color('red')
            rsa_text.set_text("ERROR: DATA INTEGRITY FAILURE")
            return line1, line2

        # Update Plot Data
        line1.set_data(df['frame'][:n], df['reality_value'][:n])
        line2.set_data(df['frame'][:n], df['vital_energy'][:n])
        return line1, line2, status_text, rsa_text

    # Define Animation object
    ani = FuncAnimation(fig, update, frames=len(df), interval=40, blit=True, repeat=False)

    # UI Buttons (Dark Mode Theme)
    ax_play = plt.axes([0.4, 0.05, 0.2, 0.06])
    ax_reset = plt.axes([0.61, 0.05, 0.1, 0.06])
    
    btn_play = Button(ax_play, 'START VALIDATION', color='#1a1a1a', hovercolor='#252525')
    btn_play.label.set_color('lime')
    btn_play.label.set_fontweight('bold')
    
    btn_reset = Button(ax_reset, 'RESET', color='#1a1a1a', hovercolor='#252525')
    btn_reset.label.set_color('white')

    def start_audit(event):
        ctrl.ani_running = True
        btn_play.label.set_text("AUDITING...")
        btn_play.label.set_color('#555555')
        fig.canvas.draw_idle()

    def reset_audit(event):
        ctrl.ani_running = False
        ctrl.current_frame = 0
        
        # RESET ANIMATION SEQUENCE
        ani.frame_seq = ani.new_frame_seq()
        
        # Reset UI Labels
        btn_play.label.set_text("START VALIDATION")
        btn_play.label.set_color('lime')
        
        # Clear Visual Data
        line1.set_data([], [])
        line2.set_data([], [])
        status_text.set_text('STATUS: STANDBY - READY TO AUDIT')
        status_text.set_color('white')
        rsa_text.set_text('RSA STATUS: WAITING...')
        
        # Redraw idle canvas
        fig.canvas.draw_idle()

    btn_play.on_clicked(start_audit)
    btn_reset.on_clicked(reset_audit)

    plt.suptitle("SPHY Reality OS: Deterministic RSA Collapse Proof", color='white', alpha=0.8)
    ax1.legend(loc='upper right', facecolor='#0a0a0a', edgecolor='#333333', labelcolor='white')
    
    plt.show()

if __name__ == "__main__":
    validated_viewer_with_controls()
