# -*- coding: utf-8 -*-
"""
ITFCT - Inverse Short-Time Fourier Transform
Reconstruction du signal audio par la méthode Overlap-Add (OLA)

@author: TP3 SON
"""

import numpy as np


def itfct(xmat, Nhop, Nfft, Fe):
    """
    Inverse Short-Time Fourier Transform (ISTFT) using Overlap-Add method
    
    Parameters:
    -----------
    xmat : ndarray, shape (M, L)
        STFT matrix from tfct function, where:
        - M = Nfft/2 + 1 (positive frequencies + DC + Nyquist)
        - L = number of frames
    Nhop : int
        Hop size (window advance parameter in samples)
    Nfft : int
        FFT size (should equal Nwin from tfct)
    Fe : float
        Sampling frequency in Hz
    
    Returns:
    --------
    y_vect : ndarray
        Reconstructed time-domain signal
    t_vect : ndarray
        Time vector corresponding to y_vect
        
    Notes:
    ------
    This function implements the Overlap-Add (OLA) algorithm to reconstruct
    a time-domain signal from its Short-Time Fourier Transform (STFT).
    
    The algorithm follows these steps:
    1. Preallocate memory for the reconstructed signal
    2. For each frame:
        - Reconstruct full FFT using Hermitian symmetry
        - Apply inverse FFT to get time-domain frame
        - Add windowed frame to output at appropriate position
    3. Normalize by the sum of squared windows
    """
    
    # ÉTAPE 1: Extract dimensions and preallocate memory
    M, L = xmat.shape  # M = Nfft/2 + 1, L = number of frames
    Nwin = Nfft  # Assuming Nwin = Nfft (standard assumption)
    
    # Calculate the length of the output signal
    # Last frame starts at (L-1)*Nhop and has length Nwin
    Lsignal = (L - 1) * Nhop + Nwin
    
    # Preallocate output signal and normalization array
    y = np.zeros(Lsignal)
    window_sum = np.zeros(Lsignal)
    
    # ÉTAPE 2: For each frame l, reconstruct the full FFT and perform IFFT
    w_vect = np.hamming(Nwin)  # Hamming window (same as in TFCT)
    
    for l in range(L):
        # Get the l-th column of xmat (M = Nfft/2 + 1 values)
        X_l = xmat[:, l]
        
        # Reconstruct the full FFT from the Hermitian symmetry
        # For a real signal: X[k] = X*[N-k]
        # Full FFT: [X_l[0], X_l[1], ..., X_l[M-1], conj(X_l[M-2]), ..., conj(X_l[1])]
        X_full = np.zeros(Nfft, dtype=complex)
        X_full[0:M] = X_l  # Positive frequencies, DC, and Nyquist
        X_full[M:Nfft] = np.conj(X_l[M-2:0:-1])  # Negative frequencies (Hermitian symmetry)
        
        # Perform inverse FFT to get the windowed frame
        y_l = np.real(np.fft.ifft(X_full, Nfft))  # Should be real due to symmetry
        
        # ÉTAPE 3: Store the frame y_l at the correct position with overlap-add
        # Each frame is positioned at l * Nhop samples from the start
        start_idx = l * Nhop
        end_idx = start_idx + Nwin
        
        # Add the windowed frame to the output (overlap-add)
        y[start_idx:end_idx] += y_l * w_vect
        
        # Accumulate window squared for normalization
        window_sum[start_idx:end_idx] += w_vect**2
    
    # ÉTAPE 4: Normalization
    # Normalize by the sum of squared windows to recover the original amplitude
    # This compensates for the overlapping windows
    y_vect = np.zeros_like(y)
    mask = window_sum > 1e-10  # Avoid division by zero
    y_vect[mask] = y[mask] / window_sum[mask]
    y_vect[~mask] = 0
    
    # Create time vector
    t_vect = np.arange(len(y_vect)) / Fe
    
    # Optional: print information about the reconstruction
    # K = np.sum(w_vect) / Nhop  # Theoretical normalization constant
    # print(f"Signal length: {len(y_vect)} samples")
    # print(f"Duration: {t_vect[-1]:.3f} seconds")
    # print(f"Window sum constant K: {K:.4f}")
    
    return y_vect, t_vect
