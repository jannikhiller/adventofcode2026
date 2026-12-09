{
  pkgs,
  ...
}:
{
  packages = with pkgs; [
    git
    jujutsu
    black
    pypy3
  ];

  languages.python = {
    enable = true;
    package = pkgs.pypy3;

    venv = {
      enable = true;
      requirements = ''
        numpy
        sympy
        z3-solver
        requests
        beautifulsoup4
      '';
    };
  };

  dotenv.enable = true;
}
