"""lance un script de la base avec les nouveaux designs (bras simples de Rayan) : python3 neuf.py video5.py v6 720 ..."""
import sys,runpy,persos; persos.RAYAN['bras']='v2'; sys.argv=sys.argv[1:]; runpy.run_path(sys.argv[0],run_name='__main__')
