"""What Sterling does. All positions in his own space (metres before the 1.16 root scale); 'a' is the arm on the viewer's left, 'b' on the viewer's right.
arm: elbow, wrist, hand shape, where the fingers point, where the back of the hand faces. head: pitch (+ chin down), roll (+ tips to viewer's right), yaw (+ turns to viewer's right), then a nudge in metres.
card: where its centre sits on the palm (toward the thumb, along the fingers) and its tilt."""
REST_B=dict(e=(.415,-.075,.165),w=(.285,-.320,.078),hand='rest',fingers=(-.22,-1,-.20),back=(.12,-.15,1))
REST_A=dict(e=(-.415,-.075,.165),w=(-.285,-.320,.078),hand='rest',fingers=(.22,-1,-.20),back=(-.12,-.15,1))
POSES={
 'idle':dict(face='smirk',head=(-1,5,10),body=dict(pitch=2,roll=2,yaw=-5,lift=(.0,.014)),
   a=dict(e=(-.455,-.035,.195),w=(-.262,-.222,.262),hand='pinch',fingers=(.93,.05,.22),back=(-.10,-1,.25)),b=REST_B),
 'pick':dict(face='invite',head=(-4,-4,-5),body=dict(pitch=7,lift=(.006,.006),fwd=(.03,.03)),
   a=dict(e=(-.410,-.130,.175),w=(-.350,-.375,.195),hand='open',fingers=(-.70,-.46,.54),back=(.05,.66,-.75)),b=dict(e=(.410,-.130,.175),w=(.350,-.375,.195),hand='open',fingers=(.70,-.46,.54),back=(-.05,.66,-.75))),
 'offer':dict(face='sly',head=(0,-5,-12),body=dict(pitch=5,roll=-2,yaw=-9,lift=(.012,0),fwd=(.05,0)),
   a=dict(e=(-.445,-.150,.180),w=(-.400,-.395,.275),hand='card',fingers=(-.06,-.14,1),back=(-.06,1,.16)),b=REST_B,card=(-.006,.128,4)),
 'clip':dict(halo=(5,5),face='tune',head=(9,7,8,(0,-.02,-.012)),body=dict(pitch=9,roll=4,yaw=6,lift=(.0,.045),fwd=(.0,.03)),
   a=REST_A,b=dict(e=(.505,-.150,.455),w=(.348,-.205,.718),hand='point',fingers=(-.52,.26,.81),back=(.84,-.42,.35))),
 'think':dict(halo=(0,-7),face='doubt',head=(1,-11,12),body=dict(pitch=1,roll=-3,yaw=8,lift=(.0,.010)),
   a=dict(e=(-.275,-.225,.190),w=(-.128,-.290,.452),hand='cheek',fingers=(.22,.08,.97),back=(-.35,-.92,.10)),b=dict(e=(.395,-.120,.150),w=(.110,-.262,.170),hand='rest',fingers=(-1,-.10,.02),back=(.05,-.75,.65))),
 'reveal':dict(face='knowing',head=(-4,-6,-14),body=dict(pitch=1,roll=4,yaw=-6,lift=(.055,-.006)),
   a=dict(e=(-.495,-.105,.545),w=(-.470,-.225,.822),hand='card',fingers=(.10,-.10,1),back=(-.16,1,.12)),b=REST_B,card=(-.004,.132,-5)),
 'win':dict(halo=(-7,5),face='laugh',head=(-13,4,3,(0,.012,.006)),body=dict(pitch=-3,lift=(.050,.050)),
   a=dict(e=(-.470,-.060,.440),w=(-.548,-.190,.735),hand='flat',fingers=(-.32,-.22,.91),back=(.30,.92,.42)),b=dict(e=(.470,-.060,.465),w=(.538,-.190,.778),hand='flat',fingers=(.26,-.22,.93),back=(-.30,.92,.42))),
 'burn':dict(halo=(4,11),face='sorry',head=(3,12,-6,(.006,0,-.020)),body=dict(pitch=1,lift=(.058,.066)),
   a=dict(e=(-.352,-.085,.200),w=(-.462,-.300,.300),hand='open',fingers=(-.78,-.50,.24),back=(.10,.42,-.9)),b=dict(e=(.352,-.085,.210),w=(.462,-.300,.325),hand='open',fingers=(.78,-.50,.28),back=(-.10,.42,-.9))),
 'face':dict(face='smirk',head=(-1,6,11),halo=(2,3),body=dict(roll=1,yaw=-6,lift=(.0,.010)),a=REST_A,b=REST_B),   # the bust, for phones and the lobby
}
