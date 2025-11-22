function main()
    clc;
    matrix = [1.02, -0.25, -0.30;
        -0.41, 1.13, -0.15;
        -0.25, -0.14, 1.21];
    vector = [0.515; 1.555; 2.780];

    disp('Coefficient matrix A:');
    disp(matrix);

    disp('Constant vector b:');
    disp(vector);

    print_system(matrix, vector);

    [x, msg] = solve_linear_system_Gauss(matrix, vector);
    fprintf("\n");
    disp('=== Results ===');
    disp(msg);
    if ~isempty(x)
        print_solution(x);
    end
end

function [x, msg] = solve_linear_system_Gauss(coefs, consts)
    n = size(coefs,1);
    rank_coefs = rank(coefs);
    rank_system = rank([coefs consts]);
    
    if rank_coefs < rank_system
        x = [];
        msg = 'System is incompatible -> no solutions.';
    elseif rank_coefs < n
        x = [];
        msg = 'System has infinite solutions.';
    else
        try
            x = coefs\consts;
            msg = 'System has a single solution.';
        catch
            x = [];
            msg = 'Singular matrix -> no single solution for system.';
        end
    end
end

function print_system(A, b)
    [n, ~] = size(A);
    disp('System of equations:');

    for i = 1:n
        eq = '';
        for j = 1:n
            coeff = A(i,j);
            if j == 1
                eq = sprintf('%g*x_%d', coeff, j);
            else
                if coeff >= 0
                    eq = [eq sprintf(' + %g*x_%d', coeff, j)];
                else
                    eq = [eq sprintf(' - %g*x_%d', abs(coeff), j)];
                end
            end
        end
        eq = [eq sprintf(' = %g', b(i))];
        disp(eq);
    end
end

function print_solution(x)
    fprintf("\n");
    disp('Resulting vector:');
    for i = 1:length(x)
        fprintf('   %.6f\n', x(i));
    end
end

main();