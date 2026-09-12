import numpy as np
from scipy.fft import fft, fftfreq
import socket
import time

# ==================================================
# 🌐 GEOTECHNICAL NETWORK CHANNELS
# ==================================================
PC_IP = "192.168.29.112"  # Your PC Server IP
PORT = 5005
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind((PC_IP, PORT))

# ==================================================
# 📊 SIGNAL PROCESSING SPECIFICATIONS
# ==================================================
SAMPLING_RATE = 100  # We capture 100 vibration readings per second (100 Hz)
DURATION = 2         # We analyze data in 2-second overlapping matrices
WINDOW_SIZE = SAMPLING_RATE * DURATION  # 200 data points per mathematical frame

print("\n==================================================")
print("     AERO-SHIELD AI: SEISMIC MATRIX ONLINE       ")
print("==================================================")
print(f" Listening for underground sensor nodes on {PC_IP}:{PORT}...")
print(" Processing seismic signals via Fast Fourier Transform (FFT).")
print("==================================================")

vibration_buffer = []

def analyze_structural_stability(signal_data):
    """
    Applies Fast Fourier Transform (FFT) to convert raw time-domain vibrations
    into the frequency domain. This allows the AI to catch the distinct low-frequency 
    micro-tremors (1Hz to 5Hz) that happen right before land shifts.
    """
    N = len(signal_data)
    
    # 1. Detrend the signal (subtract mean value to remove gravity/static bias)
    clean_signal = signal_data - np.mean(signal_data)
    
    # 2. Compute the Fast Fourier Transform (FFT)
    fft_values = fft(clean_signal)
    frequencies = fftfreq(N, 1 / SAMPLING_RATE)
    
    # Take positive frequencies only
    positive_indices = np.where(frequencies > 0)
    freqs = frequencies[positive_indices]
    amplitudes = np.abs(fft_values[positive_indices])
    
    # 3. Identify the Peak Dominant Frequency
    peak_index = np.argmax(amplitudes)
    dominant_frequency = freqs[peak_index]
    max_energy = amplitudes[peak_index]
    
    # ==================================================
    # 🔬 GEOTECHNICAL CRITICAL DECISION MATRIX
    # ==================================================
    status = "STABLE"
    
    # Early-stage landslide shifts create massive energy waves between 1.0Hz and 5.0Hz
    if max_energy > 50.0:
        if 1.0 <= dominant_frequency <= 5.0:
            status = "CRITICAL WARNING - IMMEDIATE COLLAPSE THREAT"
        else:
            status = "ANOMALY DETECTED - SEISMIC ACTIVITY HIGHER THAN BASELINE"
            
    print(f"\n[DSP ANALYSIS RESULT]: Status = {status}")
    print(f" -> Dominant Sub-Surface Frequency: {dominant_frequency:.2f} Hz")
    print(f" -> Seismic Wave Energy Amplitude: {max_energy:.2f}")

# Fallback Simulation Mode if the physical sensor node isn't plugged into the network yet
print("[SYSTEM] Starting in SIMULATION mode to verify mathematical execution...")
try:
    while True:
        # Generate artificial data: a safe baseline vs a critical failure wave
        t = np.linspace(0, DURATION, WINDOW_SIZE)
        
        # Simulate a dangerous 3.5 Hz underground shear wave right before a slide
        simulated_landslide_wave = 60 * np.sin(2 * np.pi * 3.5 * t) + np.random.normal(0, 5, WINDOW_SIZE)
        
        # Analyze the wave pattern using our FFT model
        analyze_structural_stability(simulated_landslide_wave)
        
        time.sleep(3)  # Loop every 3 seconds to update the dashboard
        
except KeyboardInterrupt:
    print("\n[SYSTEM] Shutting down seismic diagnostic arrays safely.")
    server_socket.close()
