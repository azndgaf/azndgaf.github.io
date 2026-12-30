# Abre a Fatia 1 direto no quarto, em tela cheia, sem o editor. -atalho cria o ícone na área de trabalho. -prova grava os quadros e fecha sozinho.
param([switch]$atalho,[switch]$prova)
$ue='D:\Unreal\UE_5.9\Engine\Binaries\Win64\UnrealEditor.exe'; $proj='D:\CrimeHediondo-Unreal\CrimeHediondo\CrimeHediondo.uproject'
$py=(Resolve-Path (Join-Path $PSScriptRoot '..\jogar_fatia1.py')).Path -replace '\\','/'
$a="`"$proj`" /Game/Fatia1/Fatia1 -game -fullscreen -ResX=1920 -ResY=1080 -nosplash -ExecCmds=`"py $py`""
if($atalho){ $s=(New-Object -ComObject WScript.Shell).CreateShortcut((Join-Path ([Environment]::GetFolderPath('Desktop')) 'Cr1me Hed1ondo - Fatia 1.lnk')); $s.TargetPath=$ue; $s.Arguments=$a; $s.WorkingDirectory=Split-Path $proj; $s.Description='Abre direto no quarto'; $s.Save(); 'atalho criado'; exit }
if($prova){ $a=$a -replace '-fullscreen','-windowed' ; $a+=' -abslog=D:\CrimeHediondo-Unreal\trabalho_ordem10\jogo.log' }
(Start-Process $ue -ArgumentList $a -PassThru).Id
