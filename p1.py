import pandas as pd
from datetime import datetime
from colorama import Fore, Style

def write_comment_df(comment, df, file_handle=None):
    """
    Writes a comment line followed by a DataFrame to a file or standard output

    Args:
        comment: String comment to write
        df: DataFrame to write
        file_handle: File handle to write to. If None, prints to standard output
    """
    if file_handle:
        file_handle.write(f"# {comment}\n")
        df.to_csv(file_handle, index=False)
    else:
        print(f"# {comment}")
        print(df.to_csv(index=False))

df2 = pd.read_csv('tips.csv', sep=',')
with open ( "output.csv", "w") as fil:
    write_comment_df(f"Created {datetime.now():%A %m/%d/%Y @ %-I:%M:%S %p}", df2, fil )


df2['percent'] = df2['tip'] / df2['total_bill'] * 100
for r in range(len(df2)):
    bill = df2.iloc[r]['total_bill']
    tip = df2.iloc[r]['tip']
    percent = df2.iloc[r]['percent']
    print(f"{bill:>10,.2f}   {tip:>10.2f}    {Fore.LIGHTYELLOW_EX}{Style.BRIGHT}{percent:>10.2f}%{Style.RESET_ALL}")


print(df2.sort_values(by='percent', ascending=False).to_string(index=True))

# for r in range(len(df2 )):
#     print(df2.iloc[r])
