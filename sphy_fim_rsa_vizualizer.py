"""
SPHY Audit Viewer: Deterministic Integrity Validator
Author: Deywe Okabe
"""

import pandas as pd
import hashlib
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

def validated_viewer(filename="sphy_audit_data.parquet"):
    if not os.path.exists(filename):
        print("Error: Dataset not found. Run the generator first.")
        return

    df = pd.read_parquet(filename)
    fig, ax1 = plt.subplots(figsize=(12, 7))
    ax2 = ax1.twinx()
    
    line1, = ax1.plot([], [], color='cyan', lw=3, label="Reality (Audited)")
    line2, = ax2.plot([], [], color='magenta', linestyle='--', label="Vital Energy Drain")
    
    # Text displays for the "Inconvenient Truth"
    status_text = ax1.text(0.02, 0.95, '', transform=ax1.transAxes, fontweight='bold', fontsize=12)
    rsa_text = ax1.text(0.02, 0.90, '', transform=ax1.transAxes, color='yellow', 
                        bbox=dict(facecolor='black', alpha=0.8))
    
    ax1.set_xlim(0, len(df))
    ax1.set_ylim(0.985, 1.005)
    ax2.set_ylim(0, df['vital_energy'].max() + 10)
    
    def update(n):
        row = df.iloc[n]
        
        # REAL-TIME SHA-256 RE-VALIDATION
        check_content = f"frame_{int(row['frame'])}_{row['reality_value']}_{row['vital_energy']}_{row['rsa_message']}"
        calculated_hash = hashlib.sha256(check_content.encode()).hexdigest()
        
        if calculated_hash == row['sha256_audit']:
            status_text.set_text(f"FRAME {n}: SHA-256 VALID [AUTHENTIC DATA]")
            status_text.set_color('lime')
            rsa_text.set_text(row['rsa_message'])
        else:
            status_text.set_text(f"FRAME {n}: INTEGRITY BREACH! [DATA TAMPERED]")
            status_text.set_color('red')
            rsa_text.set_text("ERROR: UNAUTHORIZED MODIFICATION")
            return line1, line2

        line1.set_data(df['frame'][:n], df['reality_value'][:n])
        line2.set_data(df['frame'][:n], df['vital_energy'][:n])
        return line1, line2, status_text, rsa_text

    ani = FuncAnimation(fig, update, frames=len(df), interval=40, repeat=False)
    plt.title("SPHY Reality OS: Deterministic RSA Collapse Proof")
    ax1.set_xlabel("Audited Frames (SHA-256 Verified)")
    ax1.legend(loc='upper right')
    plt.grid(alpha=0.2)
    plt.show()

if __name__ == "__main__":
    import os
    validated_viewer()
