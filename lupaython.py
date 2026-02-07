import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), ".")))

from lupaython.modules import test_mod as tsm


BASE_DIR = "./" #os.path.dirname(os.path.abspath(__file__))

path = "./src/info.json"
fig = '''                                                       
=================================================================================

                                                 ##    ###                         
 ###     ##   ###  ########    ##                ##    ###                        
 ###     ##   ###  ###   ##   ####    ##   ### ####### ########  ######  ######## 
 ###     ##   ###  ########  ##  ##   ###  ###   ##    ###  ### ##   ### ##   ### 
 ###     ##   ###  ###      ########   #######   ##    ###  ### ##   ### ##   ### 
 ######  ########  ###     ###    ###      ###   ##    ###  ###  ######  ##   ###  
                                        ####                                     

================================================================================= 
                                                                                  '''

def main():
    print(fig)

    # Una vez comprobada la información, (1.3): se correrán los test unitarios
    results = tsm.exec_test(path="./src/test")
    #print(results)
    # (1.4): Cuando acaben los test unitarios se recopilan los resultados y se muestran al usuario
    tsm.print_results(results)

if __name__ == "__main__":
    #fil.compress(path = BASE_DIR, folder_name="src", output_path = "submit.zip")
    main()
