import numpy as np
import numpy.typing as npt
from typing import Tuple

def main():
    pass




#################################################
#                                               #
#          Core components                      #
#                                               #
#################################################

class time_signal: #smallest unit    
    signal: npt.NDArray[np.float64]
    freq_specturm: "fft_result"
    fs : float # sample freq

    def __init__(self, signal):
        self.signal = signal
        
    def split(self, 
              start_idx,
              end_idx, 
              ):
        return time_signal(self.signal[start_idx:end_idx,:])
    
    def calculate_fft(self):
        self.freq_specturm = fft_result(self)

    @property
    def len(self):
        return len(self.signal)
    
    @property
    def start_time(self):
        return self.signal[0,0]
    
    @property
    def end_time(self):
        return self.signal[-1,0]
    
class fft_result:
    frequency_bins : npt.NDArray[np.float64]
    magnitude      : npt.NDArray[np.complex128]
    fs             : float
    bin_spacing    : float # fs/N for sample freq

    def __init__(self, sig: time_signal):
        sig_len = sig.len
        self.fs = sig.fs

        self.bin_spacing = sig.fs / sig_len
        self.magnitude = np.fft.fft(sig.signal[:,1], sig.len )


#################################################
#        Frequency/modal components             #
#                                               #
#       creating modes/white noise              #
#################################################

#used for creating the time_series signal to analyses
class freq_component(time_signal):
    time_range: npt.NDArray[np.float64]
    frequency: float
    amplitude: float
    phase: float

    def __init__(self,
                    time_range,
                    amplitude,
                    frequency,  # rad/s
                    phase
                    ):
        self.time_range = time_range
        self.frequency = frequency
        self.amplitude = amplitude
        self.phase     = phase

        x = time_range
        y = self.amplitude * np.sin( time_range* self.frequency + phase)
        self.signal = np.column_stack( (x, y) )
        
class noise(time_signal):
 # note to make each rng_generators to match, they need the same seed and to be at the same state in the generator.
#   e.g doing rng_gen.normal(...) - rng_gen.normal(...) will not be zero since they don't start at same point
#   However following will be zero np.random.default_rng(seed).normal(...) - np.random.default_rng(seed).normal(...)
#       Since two generator objs are created.
    def __init__(self, time_range, sigma, seed=42):
        rng_gen = np.random.default_rng(seed) 
        x = time_range
        y = rng_gen.normal(loc=0, scale=sigma, size=time_range.shape)
        self.signal = np.column_stack( (x, y) )

#################################################
#                                               #
#             PSD Calculation                   #
#           Using Welch method                  #
#################################################
    
#note 
#  window length  - Defines the frequency resolution (e.g. freq bins, similar to the total length for a normal FFT)
#                 - Also defines the time range of result freq spectrum 
#                       E.g. a window of 10 minutes at 4 pm would that we observed the spectral content between  3:55 -> 4:05
#   Advancement   - defines how much overlap there is. Mainly controls how often an update can occur 
#                   (e.g. 5 minute advance then we can't get a 1 minute update since not enough FFT in group)
#                 -  The advacement control how many segments there would be, a low advacement means many FFT to average.
#                 - Can also control how "smooth" the output is.
#   
class PSD_split:
    time_series_data: time_signal
    window_length: int # current number of samples 
    advancement  : int # how fast the window are advancing # current number of samples 


    #Len is (T-W / A) +1 for t sig length, W window lenght A advancement len
    segments: dict[Tuple[float,float], time_signal] 

    def __init__(self, # assuming time is unit of samples
                 time_series_data,
                 window_length,
                 advancement
                 ):
        self.time_series_data = time_series_data
        self.window_length = window_length # current number of samples 
        self.advancement = advancement     # current number of  samples
        
    #Calculate each of the segments and their corrosponding FFT
    def PSD_stage_1(self):
        self.segments = self.create_segments()
        for each_segment in self.segments.values():
            each_segment.calculate_fft()
        
    #matching up all the 
    def PSD_stage_2(self, selected_time: list[int]):
        raise NotImplemented('TOdo: group up ffts using:' \
        '1) The selected time' \
        '2) The window length' \
        "3) The segments (start,end) index"
        )

    def create_segments(self):
        T = self.time_series_data.len
        W = self.window_length
        A = self.advancement
        # total_number_windows = (T-W)/A +1 
        stop_window = (T-W) + 1

        segments = {}
        # looping every A advancement step - > we extract a new window
        for seg_start in range(0, stop_window, A): 
            segment = self.time_series_data.split(start_idx=seg_start,
                                                end_idx=seg_start + W
                                                )
            
            #apply desired window to the section
            raise NotImplemented('Requires windowing')
            segments[(seg_start, seg_start + W)] = segment

        return segments
        
    #converts the time from human readable notation into index notation
    def time_to_sample(self): 
        raise NotImplemented('Not yet implemented')
        
    
    
#########################################
#######                             #####
#######    Run main method          #####
#######                             #####
#########################################

if __name__=="__main__":
    main()