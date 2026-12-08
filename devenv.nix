{
  pkgs,
  ...
}:

{
  packages = with pkgs; [
    git
    jujutsu
    black
  ];

  languages.python = {
    enable = true;
    package = pkgs.python3.withPackages (ps: [
      ps.numpy
      ps.sympy
      ps.z3-solver
    ]);
  };
}
