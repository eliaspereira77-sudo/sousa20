
[Setup]
AppName=SOUSA 2.0
AppVersion=1.1.0
AppPublisher=Holding Familiar Sousa
DefaultDirName={autopf}\SOUSA 2.0
DefaultGroupName=SOUSA 2.0
OutputDir=C:\Users\Dionisio Lima\OneDrive\Área de Trabalho\SOUSA_2.0_PRODUCAO\distribuicao\03_WINDOWS
OutputBaseFilename=SOUSA_2.0_Instalador_Oficial
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest

[Languages]
Name: "brazilianportuguese"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"

[Files]
Source: "C:\Users\Dionisio Lima\OneDrive\Área de Trabalho\SOUSA_2.0_PRODUCAO\frontend\*"; DestDir: "{app}\frontend"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "C:\Users\Dionisio Lima\OneDrive\Área de Trabalho\SOUSA_2.0_PRODUCAO\agents\*"; DestDir: "{app}\agents"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "C:\Users\Dionisio Lima\OneDrive\Área de Trabalho\SOUSA_2.0_PRODUCAO\scripts\*"; DestDir: "{app}\scripts"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{commondesktop}\SOUSA 2.0"; Filename: "{app}\frontend\splash.html"
Name: "{group}\Desinstalar SOUSA 2.0"; Filename: "{uninstallexe}"

[Run]
Filename: "{app}\frontend\splash.html"; Description: "Iniciar SOUSA 2.0"; Flags: nowait postinstall skipifsilent
