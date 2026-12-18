"""Where the code and the data live. Every location can be overridden with an environment variable.

LTW_DATA               study data root (pulls, panels, census files); default /mnt/f/ltw_2022
LTW_BINANCE_DATASET    local Binance archive (spot_klines_1d, funding, ...) in 1_full/2_holdout/3_new parts
LTW_BINANCE_UM_TRADES  Binance USD-M trades in parquet, used only by spread_check.py
LTW_KRAKEN_ZIP         Kraken's free OHLCVT full-history zip, used only by kraken_daily.py
COINGECKO_API_KEY      CoinGecko Pro key; if unset, read from COINGECKO_KEY_FILE (default ~/.coingecko_key,
                       a line COINGECKO_API_KEY=...)
Outputs (results/, stablecoins.txt) are written inside the repo."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.environ.get('LTW_DATA', '/mnt/f/ltw_2022')
BINANCE_DATASET = os.environ.get('LTW_BINANCE_DATASET', '/mnt/f/binance_dataset')
BINANCE_UM_TRADES = os.environ.get('LTW_BINANCE_UM_TRADES', '/mnt/f/binance_um_trades_parquet')
KRAKEN_ZIP = os.environ.get('LTW_KRAKEN_ZIP', '/mnt/f/kraken_ohlcvt/Kraken_OHLCVT_Full.zip')


def coingecko_key():
    """CoinGecko Pro key from COINGECKO_API_KEY, else from the file COINGECKO_KEY_FILE (a line COINGECKO_API_KEY=...)."""
    if os.environ.get('COINGECKO_API_KEY'):
        return os.environ['COINGECKO_API_KEY']
    import re
    text = open(os.path.expanduser(os.environ.get('COINGECKO_KEY_FILE', '~/.coingecko_key'))).read()
    return re.search(r'COINGECKO_API_KEY=["\']?([^\s"\']+)', text).group(1)
