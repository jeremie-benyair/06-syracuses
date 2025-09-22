#### Fonctions secondaires


# imports
from plotly.graph_objects import Scatter, Figure


### NE PAS MODIFIER ###
def syr_plot(lsyr):
    title = "Syracuse" + " (n = " + str(lsyr[0]) + " )"
    fig = Figure({  'layout':   { 'title': {'text': title},
                                'xaxis': {'title': {'text':"x"}},
                                'yaxis': {'title': {'text':"y"}},
                                }
                }
    )

    x = [ i for i in range(len(lsyr)) ]
    t = Scatter(x=x, y=lsyr, mode="lines+markers", marker_color = "blue")
    fig.add_trace(t)
    fig.show()
    # fig.write_html('fig.html', include_plotlyjs='cdn')
    return None
#######################

def syracuse_l(n):
    u0=n
    l = [ u0]
    while u0 !=1:
        if u0%2==0:
            u0=u0/2
            l.append(u0)
        else:
            u0=3*u0+1
            l.append(u0)
    return l

def temps_de_vol(l):
    for k in range(len(l)):
        if l[k]==1:
            return k 
   



def temps_de_vol_en_altitude(l):
    u_0=l[0]
    for k in range(len(l)-1):
        if l[k+1]<u_0:
            return k 
           

        
    


def altitude_maximale(l):
    return max(l)

   
    
    


#### Fonction principale


def main():

    # vos appels à la fonction secondaire ici
    lsyr = syracuse_l(15)
    syr_plot(lsyr)
    print(temps_de_vol(lsyr))
    print(temps_de_vol_en_altitude(lsyr))
    print(altitude_maximale(lsyr))


if __name__ == "__main__":
    main()
    