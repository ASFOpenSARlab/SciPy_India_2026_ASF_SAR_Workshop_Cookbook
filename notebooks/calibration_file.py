# -*- coding: utf-8 -*-
"""
Created on Thu Jul 23 15:24:57 2026

@author: shubh
"""

from xml.dom import minidom

line_spaces,ls_sigma,ls_gamma=[],[],[]
    
xmldoc = minidom.parse(r'../datasets/S1_test_6_2018/annotation/calibration/calibration-s1a-iw-grd-vv-20180206t010949-20180206t011014-020479-023059-001.xml')
itemlist = xmldoc.getElementsByTagName('line') 
sigma_n=xmldoc.getElementsByTagName('sigmaNought') 
gamma_n=xmldoc.getElementsByTagName('gamma') 



m=6845  ######## y coordinate...or height
n=5436  ########## x coord


for i in range(len(itemlist)):
    line_spaces.append(int(itemlist[i].firstChild.nodeValue))
    
    
for i in range(len(line_spaces)):
    if line_spaces[i]<=m<=line_spaces[i+1]:
        index=i
        
        
sigma_coeff="".join(sigma_n[index].firstChild.nodeValue.split())
gamma_coeff="".join(gamma_n[index].firstChild.nodeValue.split())
    

for i in range(0,len(sigma_coeff),12):
    ls_sigma.append(float(sigma_coeff[i:i+12]))
    ls_gamma.append(float(gamma_coeff[i:i+12]))      
    
    
index_sigma=int(n/40)
index_unravel=n%40        
    
sigma_arr=ls_sigma[index_sigma-1:index_sigma+3]



i1=index_sigma-1
i2=index_sigma+2

import numpy as np

arr1=np.linspace(sigma_arr[0],sigma_arr[1],num=40,endpoint=False)
arr2=np.linspace(sigma_arr[1],sigma_arr[2],num=40,endpoint=False)
arr3=np.linspace(sigma_arr[2],sigma_arr[3],num=40,endpoint=True)
ar=np.concatenate((arr1,arr2,arr3),axis=0)


line_interval=line_spaces[1]-line_spaces[0]



sigma_coeff_array=np.array([ar,]*line_interval)



from osgeo import gdal

origin=(line_spaces[index],(index_sigma-1)*40)


im=gdal.Open(r"../datasets/S1_test_6_2018/measurement/s1a-iw-grd-vv-20180206t010949-20180206t011014-020479-023059-001.tiff").ReadAsArray()

sigma_nought=im[m,n]**2/(sigma_coeff_array[m-origin[0],n-origin[1]])**2
