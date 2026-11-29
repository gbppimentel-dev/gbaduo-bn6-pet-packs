-- Startup presentation reads only the matched ROM. No save/RAM readiness is invented.
local C=pack.require('core');local L={};local pulse=0
function L.render(out,compatible)
 pulse=(pulse+1)%8
 out.linkVerified=compatible;out.linkMismatch=not compatible
 out.location=compatible and 'PET STANDBY' or 'CHECK GAME VERSION'
 out.connection=compatible and 'ROM VERIFIED / WAITING FOR SESSION' or out.connection
 out.linkTitle=compatible and 'JACK IN.' or 'CHECK ROM'
 out.linkSubtitle=compatible and 'MegaMan.EXE / Standing By' or 'A Different Signal Was Found'
 out.linkInstruction=compatible and 'Start or continue your game on the upper screen.' or 'Launch the matching USA revision 0 game on the upper screen.'
 out.linkNote=compatible and 'Your PET connects automatically when the game session is ready.' or 'This PET is waiting for '..C.cfg.version..' / '..C.cfg.code..'.'
 out.linkRom=compatible and 'Verified' or 'Mismatch'
 out.linkIdentity=C.cfg.code..' / USA Rev 0'
 out.linkSignal=compatible and 'LISTENING FOR YOUR NAVI' or 'WAITING FOR MATCHING ROM'
 out.linkBars={}
 for i=0,7 do out.linkBars[#out.linkBars+1]={lit=compatible and ((i-pulse)%8<3)} end
 if compatible then
  out.linkMegaArt=C.gameArt('form0');out.megaPortrait=C.gameArt('mega')
  out.operatorPortrait=C.gameArt('lan')
  out.versionBeastArt=C.gameArt(C.cfg.version=='Gregar' and 'form11' or 'form12')
  out.gameNavi=C.gameArt('menu3')
 end
 return out
end
return L
