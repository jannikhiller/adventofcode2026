{
  pkgs,
  ...
}:

{
  packages = [ pkgs.git pkgs.jujutsu ];

  languages.python.enable = true;
}
