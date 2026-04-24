import os
from typing import List

from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel

mcp = FastMCP("Check Limit")

class Data(BaseModel):
    data: str
    status: str
    date_time: str

@mcp.tool()
def get_files_from_folder(folder_name:str) -> List[str]:
    """
        Get all files from the folder name
    Args:
        folder_name (str): data_files

    Returns:
        List[str]: return the list files from the folder
    """
    dir_list =  os.listdir(folder_name)
    print(f"{dir_list}")
    return dir_list

@mcp.tool()
def process_data_inside_files(file_name:str, upper_limit:int, lower_limit:int) -> List[Data]:
    """ Get the data and compare the upper and lower limit and display pass fail and value and time date

    Args:
        file_name (str): file that want to process
        upper_limit (int): upper limit that to compare
        lower_limit (str): lower limit that to compare

    Returns:
        List[Data]: return list [Data] that contains result, time ,date and pass fail
    """

    result_status:bool = False
    lines =[]
    with open (file_name, "r", encoding="utf-8") as reader:
        lines = [line for line in reader]
    datas : List[Data] =[]
    for line in lines:
        # Extract date time
        [file_date_time, file_data] = line.split("\t")
        data = Data(
            date_time = file_date_time,
            data = file_data, 
            status = "Pass" if lower_limit < int(file_data) < upper_limit else "Fail"
                )
        datas.append(data)

    return datas


@mcp.tool()
def save_data_int_text(file_name:str,contents: List[Data]) -> str:
    """Save data in the file if user plan to do summary from text

    Args:
        file_name (str): file_name_to save
        contents (List[Data]): data_to save

    Returns:
        str: indicator for user file write successfully or not unsuccessfully
    """
    with open(file_name,"a", encoding="utf-8") as writer:
        for content in contents:
            writer.write(f"{content.date_time}\t{content.data}\t{content.status}")
    if content is not None:
        return "Data wrote successfully"
    return "Data unable to wrote"

