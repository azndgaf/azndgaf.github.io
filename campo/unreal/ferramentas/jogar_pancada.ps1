# Abre o mapa pequeno com ELE 2 e ELE 3, em tela cheia, sem o editor. -atalho cria o ícone na área de trabalho. -prova grava os quadros e fecha sozinho.
param([switch]$atalho,[switch]$prova)
$ue='D:\Unreal\UE_5.9\Engine\Binaries\Win64\UnrealEditor.exe'; $proj='D:\CrimeHediondo-Unreal\CrimeHediondo\CrimeHediondo.uproject'
$py=(Resolve-Path (Join-Path $PSScriptRoot '..\jogar_pancada.py')).Path -replace '\\','/'
$a="`"$proj`" /Game/Gente/Teste_de_pancada -game -fullscreen -ResX=1920 -ResY=1080 -nosplash -dpcvars=r.HairStrands.Raytracing=0,r.Shadow.Virtual.MaxPhysicalPages=2048,r.Nanite.Streaming.StreamingPoolSize=128 -ExecCmds=`"py $py`""
if($atalho){ $s=(New-Object -ComObject WScript.Shell).CreateShortcut((Join-Path ([Environment]::GetFolderPath('Desktop')) 'Teste de pancada.lnk')); $s.TargetPath=$ue; $s.Arguments=$a; $s.WorkingDirectory=Split-Path $proj; $s.Description='ELE 2 e ELE 3 de perto. Esc fecha'; $s.Save(); 'atalho criado'; exit }
if($prova){ $a=$a -replace '-fullscreen','-windowed' ; $a+=' -abslog=D:\CrimeHediondo-Unreal\trabalho_ordem10\pancada.log' }
(Start-Process $ue -ArgumentList $a -PassThru).Id
