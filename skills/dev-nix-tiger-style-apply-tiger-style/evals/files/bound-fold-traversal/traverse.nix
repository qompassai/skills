{ lib }:
let
  walk = node:
    if node ? children
    then builtins.foldl' (acc: child: acc + walk child) node.value node.children
    else node.value;
in
{
  summariseTree = tree: walk tree;
}
