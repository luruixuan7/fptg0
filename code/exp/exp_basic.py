import os
import torch
from models import TSF_Informer, TSF_Autoformer, TSF_FEDformer, TSF_Pyraformer, iTransformer, PatchTST, DLinear, FreTS, TexFilter, PaiFilter, RLinear, GLinear, FITS, MixLinear, MixFLinear, MixFLinear_noPhase, MixFLinear_noFiLM, MixFLinear_singlePred, MixFLinear_shallowFreq, MixFLinear_freqOnly, MixFLinear_freqRetain_025, MixFLinear_freqRetain_050, MixFLinear_freqRetain_075, MixFLinear_depth1, MixFLinear_depth2, MixFLinear_depth4, MixFLinear_depth5


class Exp_Basic(object):
    def __init__(self, args):
        self.args = args
        self.model_dict = {
            "Informer": TSF_Informer,
            "Autoformer": TSF_Autoformer,
            "FEDformer": TSF_FEDformer,
            "Pyraformer": TSF_Pyraformer,
            "iTransformer": iTransformer,
            "PatchTST": PatchTST,
            "DLinear": DLinear,
            "FreTS": FreTS,
            "TexFilter": TexFilter,
            "PaiFilter": PaiFilter,
            "RLinear": RLinear,
            "GLinear": GLinear,
            "FITS": FITS,
            "MixLinear": MixLinear,
            "MixFLinear": MixFLinear,
            "MixFLinear_noPhase": MixFLinear_noPhase,
            "MixFLinear_noFiLM": MixFLinear_noFiLM,
            "MixFLinear_singlePred": MixFLinear_singlePred,
            "MixFLinear_shallowFreq": MixFLinear_shallowFreq,
            "MixFLinear_freqOnly": MixFLinear_freqOnly,
            "MixFLinear_freqRetain_025": MixFLinear_freqRetain_025,
            "MixFLinear_freqRetain_050": MixFLinear_freqRetain_050,
            "MixFLinear_freqRetain_075": MixFLinear_freqRetain_075,
            "MixFLinear_depth1": MixFLinear_depth1,
            "MixFLinear_depth2": MixFLinear_depth2,
            "MixFLinear_depth4": MixFLinear_depth4,
            "MixFLinear_depth5": MixFLinear_depth5,
                                                        }
        self.device = self._acquire_device()
        self.model = self._build_model().to(self.device)

    def _build_model(self):
        raise NotImplementedError
        return None

    def _acquire_device(self):
        if self.args.use_gpu:
            os.environ["CUDA_VISIBLE_DEVICES"] = str(
                self.args.gpu) if not self.args.use_multi_gpu else self.args.devices
            device = torch.device("cuda:{}".format(self.args.gpu))
            print("Use GPU: cuda:{}".format(self.args.gpu))
        else:
            device = torch.device("cpu")
            print("Use CPU")
        return device

    def _get_data(self):
        pass

    def vali(self):
        pass

    def train(self):
        pass

    def test(self):
        pass