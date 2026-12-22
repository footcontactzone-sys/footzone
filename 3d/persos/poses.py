"""Poses fixes : portrait d'expression et photo de groupe (aucune animation)."""
EXPR_=dict(ancien=dict(yaw=-.16,chest=(-.03,.02,.06),head=(-.06,-.06,.06)),yanis=dict(yaw=.20,chest=(-.03,-.03,-.06),head=(-.10,.08,-.10)),ines=dict(yaw=-.24,chest=(.05,0,.06),head=(.12,-.04,.10)),karim=dict(yaw=.16,chest=(.08,0,0),head=(.12,.05,-.08)),theo=dict(yaw=-.12,chest=(.03,0,0),head=(-.02,.07,.08),mainl='poing'))
GROUPE=dict(
    ancien=dict(loc=(-2.25,2.2,0),yaw=.10,hipr=(0,-.03,.03),chest=(-.04,.02,-.04),head=(-.03,-.04,-.04),handr=(.55,-.15,-3.05),handl=(-.55,-.15,-3.05),footl=(-.70,.06,0,0,-.25),footr=(.66,.0,0,0,.22)),
    rayan=dict(loc=(2.3,2.4,0),yaw=-.10,chest=(.02,-.02,.04),head=(.03,.02,.05),handl=(-.80,-.3,-2.98),handr=(.80,-.3,-2.98),footl=(-.72,.06,0,0,-.25),footr=(.72,.06,0,0,.25)),
    theo=dict(loc=(-7.0,1.4,0),yaw=.28,chest=(.02,.03,-.04),head=(.02,.08,-.10),handl=(-.72,-.35,-3.00),mainl='poing',handr=(.75,-1.0,-2.1),elbr=(.6,1,-.3),mainr='ouverte',footl=(-.60,.1,0,0,-.2),footr=(.62,-.2,0,0,.25)),
    karim=dict(loc=(6.75,1.4,0),yaw=-.26,chest=(.03,0,.05),head=(.06,-.03,.08),handl=(-.55,-.12,-3.08),handr=(.62,-.50,-2.50),elbr=(1,.45,0),footl=(-.70,.0,0,0,-.25),footr=(.68,.1,0,0,.28)),
    mehdi=dict(loc=(0,-2.6,0),yaw=.0,hip=(-.08,0,-.06),hipr=(0,-.04,.05),chest=(-.03,.05,-.06),head=(-.03,-.03,-.04),handl=(-.55,-.12,-3.12),handr=(.10,-.32,-1.95),elbr=(1,.55,-.1),mainr='poing',handdr=(-.3,-.6,-.5),handxr=(0,-1,-.4),footl=(-.60,.1,0,0,-.22),footr=(.72,-.35,0,0,.35)),
    yanis=dict(loc=(-4.5,-2.2,0),yaw=.22,hip=(.08,0,-.06),hipr=(0,.04,-.04),chest=(-.04,-.04,-.05),head=(-.08,.07,-.08),handl=(-.55,-.1,-3.1),handr=(.60,-.25,-3.0),footl=(-.66,-.25,0,0,-.32),footr=(.55,.1,0,0,.18)),
    ines=dict(loc=(4.4,-2.3,0),yaw=-.42,hipr=(0,-.03,.03),chest=(-.02,.03,.06),head=(-.03,-.05,.12),handl=(-.05,-.34,-1.95),elbl=(-1,.6,-.1),mainl='poing',handdl=(.3,-.6,-.5),handxl=(0,-1,-.4),handr=(.52,-.12,-3.08),footl=(-.60,-.1,0,0,-.28),footr=(.56,.06,0,0,.20)))
FACES=dict(ancien='joie',rayan='concentration',theo='stress',karim='colere',mehdi='provocation',yanis='malin',ines='sourire')
