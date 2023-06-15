def align(ylim, percent=False):
    gran = max(ylim[0]*0.1, ylim[1]*0.1)
    if percent == True:
        gran =  gran//0.05*0.05
        if gran < 0.05: gran = 0.05
    else:
        gran = gran//5*5
        if gran < 5: gran = 5
    align_ylim = (ylim[0]//gran*gran, (ylim[1]+gran)//gran*gran)
    return align_ylim