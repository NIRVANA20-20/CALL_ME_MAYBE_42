from read_file import ReadJson
from file_name import FileName

d = ReadJson.read_file(FileName.FUNCTIONS_DEFINITION.value)


print(d[0]["parameters"])
