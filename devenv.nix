{
  pkgs,
  ...
}:

{
  packages = with pkgs; [ git jujutsu black ];

  languages.python.enable = true;
}
