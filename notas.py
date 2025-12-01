#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Dec  1 18:21:47 2025
@author: Andres Balaguera
@input:
    gmode refers to one of the seven greek modes, namely
    jonico
    dorico
    frigio
    lidio
    mixolidio
    eolico
    locrio

    a_notas_short refers to an array in which we can set one (or more) fundamental notes
"""

#------------------------------------------------------------------------------------------------------
gmodo="locrio"
a_notas_short=["G#"]
#------------------------------------------------------------------------------------------------------
#------------------------------------------------------------------------------------------------------
#------------------------------------------------------------------------------------------------------
#------------------------------------------------------------------------------------------------------



import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
factor=np.pi/180.0
#------------------------------------------------------------------------------------------------------
#Set the 12 notes from the chromatic scale:
a_notas=['C', 'C#','D','D#','E','F','F#','G','G#','A','A#','B']
#Set the structure of the major scañe
modo_mayor=[0,2,4,5,7,9,11,12]
#Define dictionary to fill in the structures of the different modes
modos={"jonico":[],"dorico":[],"frigio":[],"lidio":[],"mixolidio":[],"eolico":[],"locrio":[]}
#Write the name of the modes
n_modes=["Jónico", "Dórico","Frigio","Lidio","Mixolidio","Eólico","Locrio"]
nn_modes=["jonico", "dorico","frigio","lidio","mixolidio","eolico","locrio"]
#------------------------------------------------------------------------------------------------------
#Set the modes. The Major scale is also the Ionian mode, which defines the "natural scale".
#The other modes are just flips towards the right
"""
modos = {
        "jonico":    [0,2,4,5,7,9,11],
        "dorico":    [0,2,3,5,7,9,10],    
        "frigio":    [0,1,3,5,7,8,10],    
        "lidio":     [0,2,4,6,7,9,11],  
        "mixolidio": [0,2,4,5,7,9,10],    
        "eolico":    [0,2,3,5,7,8,10], 
        "locrio":    [0,1,3,5,6,8,10]    
}
"""

#------------------------------------------------------------------------------------------------------
#Esta función construye los modos griegos basada en el modo jonico
def get_modes(modos):
    #Assign the major scale to the ionian mode
    for i in range(0,len(modo_mayor)): modos["jonico"].append(modo_mayor[i])
    #Assign 0 to the first label of each mode
    for M in modos:  modos[M].append(0) 
    #Loop over the modes    
    for m in range (1,len(nn_modes)):   
        ref_mode=nn_modes[m-1]
        current_mode=nn_modes[m]
        a=0
        for i in range(1,7):
            a+=modos[ref_mode][i+1]-modos[ref_mode][i]
            modos[current_mode].append(a)
        a+=modos[ref_mode][1]-modos[ref_mode][0]
        modos[current_mode].append(a)

        print (nn_modes[m],"  ",modos[current_mode])
    return modos
#------------------------------------------------------------------------------------------------------
# Esta función determina la tonalidad (mayor o menor) de los acordes que salen en cada modo.
# Para solo necesitamos la distancia entre la tonica (0) y la tercera (2)
def get_intervals(name_modo): 
    tonalidad=[]
    n_notes = len(modos[name_modo])
    for i in range(0,n_notes): #loop sobre los elementos de modos[name_modo]
        root=i
        third=root+2  #jump to the the corresponing third slot
        if(third>=n_notes): #if passing to a higher octave, 
            d=modos[name_modo][third-n_notes] + len(a_notas) - modos[name_modo][root]
        else:
           d=modos[name_modo][third]-modos[name_modo][root]
        if(d>=4):
            ton="mayor"
        else:
            ton="menor"
        tonalidad.append(ton)
    return tonalidad 
#------------------------------------------------------------------------------------------------------
#------------------------------------------------------------------------------------------------------
#------------------------------------------------------------------------------------------------------
def get_modo(imodo):
    if(imodo=="loc" or imodo=="locrio" or imodo=="locria" or imodo=="locri" or imodo=="Locrio" ):
        return "locrio"
    elif(imodo=="eol" or imodo=="eolico" or imodo=="eolica" or imodo=="eoli" or imodo=="Eolico" ):
            return "eolico"
    elif(imodo=="mixol" or imodo=="mixolidio" or imodo=="mix" or imodo=="mixol" or imodo=="Mixolidio" ):
        return "mixolidio"
    elif(imodo=="lid" or imodo=="lidio" or imodo=="lidia" or imodo=="Lidio" or imodo=="Lid" ):
        return "lidio"
    elif(imodo=="frig" or imodo=="frigio" or imodo=="frig" or imodo=="fr" or imodo=="Frig" ):
        return "frigio"
    elif(imodo=="dor" or imodo=="dori" or imodo=="do" or imodo=="dorico" or imodo=="Dorico"):
        return "dorico"
    elif(imodo=="jon" or imodo=="jonico" or imodo=="Jo" or imodo=="jon" or imodo=="Jonico"):
        return "jonico"
    else:
         print ("Mono no encontrado. Intente de nuevo. Joinco por defecto")
         return "jonico"
#------------------------------------------------------------------------------------------------------
def get_list_notes(imodo,tonica): #obtenga la lista de notas de este modo con tonica en tonica
    index = a_notas.index(tonica) #busca el puesto en la lista a_notas de esta tonica
    nlist=[]
    for i in range(0,len(modos[imodo])-1):
        j = modos[imodo][i]
        new_index=j+index
        if(new_index>= len(a_notas)):
                a_new_index=new_index-len(a_notas)
        else:
                a_new_index=new_index
        nlist.append(a_notas[a_new_index]) 
    return nlist

#------------------------------------------------------------------------------------------------------
def print_chords(nlist, tonalidad):

    for root in range(0,len(nlist)):
        third=root+2
        if(third>=len(nlist)):third=third-len(nlist)
        fifth=third+2
        if(fifth>=len(nlist)):fifth=fifth-len(nlist)
        seventh=fifth+2
        if(seventh>=len(nlist)):seventh=seventh-len(nlist)
        print(root+1, " ", nlist[root], "(",tonalidad[root],") : ")
        print("                   (1)",nlist[root]," (3)",nlist[third]," (5)",nlist[fifth]," (7)",nlist[seventh])

#------------------------------------------------------------------------------------------------------
#------------------------------------------------------------------------------------------------------
#------------------------------------------------------------------------------------------------------
#------------------------------------------------------------------------------------------------------
#------------------------------------------------------------------------------------------------------
#------------------------------------------------------------------------------------------------------
#------------------------------------------------------------------------------------------------------
#------------------------------------------------------------------------------------------------------

get_modes(modos)
nmodo=get_modo(gmodo) #asegura el nombre del modo


for tonica in a_notas_short:

    #------------------------------------------------------------------------------------------------------
    #------------------------------------------------------------------------------------------------------
    new_nmodes=[]
    index = nn_modes.index(nmodo)
    for i in range(0,len(n_modes)):
        new_index=i+index
        if(new_index<len(n_modes)):
            new_nmodes.append(n_modes[new_index])
        else:
            new_nmodes.append(n_modes[new_index-len(n_modes)])



    nlist=get_list_notes(nmodo,tonica) #lista de notas para ese modo y tonica
    print ("==========================================")
    print("Modo ", nmodo)
    print("Tonica ", tonica)
    print ("==========================================")
    print ("Notas correspondientes a este modo")
    print (nlist) #imprimir la lista de notas de modo y tonica
    print ("==========================================")
    print ("Acordes resultantes:")
    tonalidad=get_intervals(nmodo) #determinar la tonalidad (mayor o menor) de cada acorde generado por las notas de cada modo
    chords=print_chords(nlist, tonalidad) #imprimir los acordes resultantes 
    print ("==========================================")


    #============================================================
    #Dibujando el circulo de quintas

    # Create a figure and axis
    fig, ax = plt.subplots()
    xmin=-30
    xmax=30
    ymin=-30
    ymax=30
    ax.set_xlim(xmin,xmax)
    ax.set_ylim(ymin,ymax)


    n_notas_circulo=len(nlist)
    angles_t=[]
    angles=[]
    for j in range(0,n_notas_circulo):
        sangle=90-  j*(360./n_notas_circulo)
        fangle=sangle
        if(sangle<0):
            fangle=360-np.abs(fangle)
        angles_t.append(fangle)
        angles.append(sangle)


    #Create a circle with a centre (0, 0) and a radius of 5
    colors_all=["blue","black", "red","black","orange","black", "olive"]


    #plt.text(-35,18, nmodo, fontsize=10)
    #plt.text(-35,12,"Tónica : ", fontsize=10)
    #plt.text(-35,10, tonica , fontsize=10)
    #plt.text(-35,6,"Escala : ", fontsize=10)
    #plt.text(-35,4, tonalidad[0] , fontsize=10)


    #plt.text(-35,20,"Modo :", fontsize=10)
    #plt.text(-35,18, nmodo, fontsize=10)
    #plt.text(-35,12,"Tónica : ", fontsize=10)
    #plt.text(-35,10, tonica , fontsize=10)
    #plt.text(-35,6,"Escala : ", fontsize=10)
    #plt.text(-35,4, tonalidad[0] , fontsize=10)

    x_o=10
    y_o=10
    

    radius_or=20
    colors=["blue","red","orange", "olive"]
    widths=[4,10,16,23]

    angle_a=60
    radius_mod=widths[3]*1.05
    x_mod, y_mod = (x_o+radius_mod*np.cos(factor*angle_a),y_o+radius_mod*np.sin(factor*angle_a))
    plt.text(x_mod, y_mod, "1", rotation=angle_a-90, fontsize=9, color="black", ha="center", va="center", alpha=0.6)    #if the firtsa re to be shown
    radius_mod=widths[3]*0.78
    x_mod, y_mod = (x_o+radius_mod*np.cos(factor*angle_a),y_o+radius_mod*np.sin(factor*angle_a))
    plt.text(x_mod, y_mod, "3", rotation=angle_a-90, fontsize=9, color="black", ha="center", va="center", alpha=0.6)    #if the firtsa re to be shown
    radius_mod=widths[3]*0.5
    x_mod, y_mod = (x_o+radius_mod*np.cos(factor*angle_a),y_o+radius_mod*np.sin(factor*angle_a))
    plt.text(x_mod, y_mod, "5", rotation=angle_a-90, fontsize=9, color="black", ha="center", va="center", alpha=0.6)    #if the firtsa re to be shown
    radius_mod=widths[3]*0.25
    x_mod, y_mod = (x_o+radius_mod*np.cos(factor*angle_a),y_o+radius_mod*np.sin(factor*angle_a))
    plt.text(x_mod, y_mod, "7", rotation=angle_a-90, fontsize=9, color="black", ha="center", va="center", alpha=0.6)    #if the firtsa re to be shown


    for i in range(0,len(widths)):
        radius=widths[i]
        circle = plt.Circle((x_o, y_o), radius, fill=False, alpha=0.08, linewidth=28, color=colors[i])
        ax.add_patch(circle)


    color=iter(cm.brg(np.linspace(0,1,n_notas_circulo)))

    for j in range(0,n_notas_circulo):
        c=next(color)

        #pront modos
        radius_mod=widths[3]*1.3
        x_mod, y_mod = (x_o+radius_mod*np.cos(factor*angles_t[j]),y_o+radius_mod*np.sin(factor*angles_t[j]))
        plt.text(x_mod, y_mod, new_nmodes[j], rotation=angles_t[j]-90, fontsize=9, color="black", ha="center", va="center")    #if the firtsa re to be shown

        #print tonalidad
        radius_to=widths[3]*1.2
        x_ton, y_ton = (x_o+radius_to*np.cos(factor*angles_t[j]), y_o+radius_to*np.sin(factor*angles_t[j]))
        plt.text(x_ton, y_ton, tonalidad[j], rotation=angles_t[j]-90, fontsize=7, color="black", ha="center", va="center")    #if the firtsa re to be shown

        #pront notes: tonica
        radius_text=widths[3]
        x_t, y_t = (x_o+radius_text*np.cos(factor*angles_t[j]), y_o+radius_text*np.sin(factor*angles_t[j]))
        plt.text(x_t, y_t, nlist[j], rotation=angles_t[j]-90, fontsize=15, color=c, ha="center", va="center")    #if the firtsa re to be shown

        third=j+2
        if(third>=len(nlist)):third=third-len(nlist)

        #pront notes: tercera
        radius_text_th=radius_text*0.7
        x_th, y_th= (x_o+radius_text_th*np.cos(factor*angles_t[j]), y_o+radius_text_th*np.sin(factor*angles_t[j]))
        plt.text(x_th, y_th, nlist[third], rotation=angles_t[j]-90, fontsize=13, color=c, ha="center", va="center")    #//if the firtsa re to be shown

        fifth=third+2
        if(fifth>=len(nlist)):fifth=fifth-len(nlist)

        #pront notes: quinta
        radius_text_f=radius_text*0.4
        x_f, y_f=(x_o+radius_text_f*np.cos(factor*angles_t[j]),y_o+radius_text_f*np.sin(factor*angles_t[j]))
        plt.text(x_f, y_f, nlist[fifth], rotation=angles_t[j]-90,fontsize=11, color=c, ha="center", va="center")

        seventh=fifth+2
        if(seventh>=len(nlist)):seventh=seventh-len(nlist)
        #pront notes: septima

        radius_text_s=radius_text*0.15
        x_s, y_s = (x_o+radius_text_s*np.cos(factor*angles_t[j]), y_o+radius_text_s*np.sin(factor*angles_t[j]))
        plt.text(x_s, y_s, nlist[seventh], rotation=angles_t[j]-90,fontsize=9, color=c, ha="center", va="center")

    #---------------------------------------------------------------------------
    #---------------------------------------------------------------------------
    #---------------------------------------------------------------------------
    #---------------------------------------------------------------------------
    #Aquii hacemos las posiciones en la guitarra.

    """""

    #Cuerdas y trastes

    xmin_new=-35
    xmax_new=-16

    ymin_new=-30
    ymax_new=-20

    npi=40
    n_strings=6
    #linea horizontal para las cuerdas:
    string_names=["E","A","D","G","B","E"]
    n_strings=len(string_names)
    x_line = [xmin_new+(i+0.5)*(xmax_new-xmin_new)/npi for i in range(0,npi+1)]
    for j in range(0,n_strings): # loop sobre las  6 cuerdas
        y_c=ymin_new +j*(ymax_new-ymin_new)/(n_strings-1)
        y_mi = [y_c for i in range(0,npi+1)]
        plt.plot(x_line, y_mi, linewidth=1, color="black", alpha=0.8)
        plt.text(xmin_new-2*(xmax_new-xmin_new)/npi, y_c, string_names[j], fontsize=5 )


    #linea vertical para los trastes


    n_threats=6
    y_line_t = [ymin_new+ j*(ymax_new-ymin_new)/npi for j in range(0,npi)]
    for i in range(0,n_threats): # loop sobre los 5 trastes
        x_c=xmin_new+i*(xmax_new-xmin_new)/(n_threats-1)
        x_line_t = [x_c for j in range(0,npi)]
        plt.plot(x_line_t, y_line_t, linewidth=0.5, color="black", alpha=0.8)


    #coordenadas de  cada centro de traste y cuerda
    x_line_c = [xmin_new+(i+1)*(xmax_new-xmin_new)/n_threats for i in range(0,n_threats+1)]
    y_line_c = [ymin_new+ (j+0.5)*(ymax_new-ymin_new)/npi for j in range(0,npi)]

    print (modos["metrica"][nmodo])

    used_notes=0
    for ic in modos["metrica"][nmodo]:
        used_notes+=1
        print(ic,x_line_c[used_notes])
        y_line_cc = [y_line_c[0] for j in range(0,n_threats+1)]

        if(used_notes<n_threats):
            plt.scatter(x_line_c,y_line_cc) 


    # Set axis limits and show the plot
    """

    aspect='auto'
    plt.axis('equal')  # To ensure the aspect ratio is maintained
    plt.axis('off')

    plt.show()
    #plt.savefig("Notas/escalas"+"_"+tonica+"_"+nmodo+".png", dpi=300)
