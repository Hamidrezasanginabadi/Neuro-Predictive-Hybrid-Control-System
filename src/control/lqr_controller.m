
% lqr_controller.m
% Basic LQR design for linearised inverted pendulum (cart–pole style).
%
% This script is intentionally compact. It demonstrates:
% - definition of A, B, C, D matrices
% - choice of Q, R
% - computation of K via LQR
% - simple step simulation

clear; clc;

M = 1.0;  % cart mass
m = 0.1;  % pole mass
l = 0.5;  % pole length
g = 9.81;

A = [0 1 0 0;
     0 0 -(m*g)/M 0;
     0 0 0 1;
     0 0 ((M+m)*g)/(M*l) 0];

B = [0; 1/M; 0; -1/(M*l)];
C = eye(4);
D = zeros(4,1);

Q = diag([10 1 100 1]);
R = 0.1;

K = lqr(A,B,Q,R);

disp('LQR gain K = ');
disp(K);
