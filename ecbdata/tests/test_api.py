"""  Created on 15/04/2024::
------------- test_api.py -------------
 
**Authors**: L. Mingarelli
"""
from ecbdata import ecbdata
import json
import pytest

_MANUAL = False
series_keys = ['ICP.M.U2.Y.XEF000.3.INX',                        # Inflation
               'MNA.Q.Y.I8.W2.S1.S1.B.B1GQ._Z._Z._Z.EUR.LR.N',   # GDP
               'FM.M.U2.EUR.4F.MM.EONIA.HSTA',                   # EONIA
               'ENA.Q.Y.I8.W2.S1.S1._Z.EMP._Z._T._Z.HW._Z.N',    # Employment in hour worked
               ]

class TestECBDATA:
    def test_get_series(self):
        df = ecbdata.get_series(series_key=series_keys[0])
        assert not df.empty
        df = ecbdata.get_series(series_key=series_keys[0], start='2024-01', end='2024-03')
        assert df.TIME_PERIOD.min() == '2024-01'
        assert df.TIME_PERIOD.max() == '2024-03'
        print(df)

    def test_error(self):
        with pytest.raises(Exception):
            ecbdata.get_series(series_key="ABC.CBA", start='2024-01-01', end='2024-03-01')

    @pytest.mark.parametrize('fmt', ['jsondata', 'genericdata', 'structurespecificdata'])
    def test_formats(self, fmt):
        out = ecbdata.get_series(series_key=series_keys[0], lastnobservations=1, format=fmt)
        assert isinstance(out, str) and out
        if fmt == 'jsondata':
            json.loads(out)
        else:
            assert out.lstrip().startswith('<?xml')

    def test_bad_format(self):
        with pytest.raises(ValueError):
            ecbdata.get_series(series_key=series_keys[0], format='xlsx')




if _MANUAL:

    from connectors.certificates import where
    from connectors.certificates.proxies import PROXIES

    ecbdata.connect(proxies=PROXIES, verify=where())

    df = ecbdata.get_series(series_key=series_keys[0])

    import pandas as pd, pylab as plt
    from ecbtools import set_ecb_style
    set_ecb_style(font_size=12)

    df = ecbdata.get_series('ICP.M.U2.N.000000.4.ANR', start='2010-01')

    df.TIME_PERIOD = pd.to_datetime(df.TIME_PERIOD)
    df = df.set_index('TIME_PERIOD')

    df.OBS_VALUE.plot()
    plt.xlabel('')
    plt.ylabel('HICP Inflation [%]')
    plt.tight_layout()
    plt.savefig('HICP.png', dpi=400)
    plt.show()




