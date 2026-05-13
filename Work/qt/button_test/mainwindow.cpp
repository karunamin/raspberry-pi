#include "mainwindow.h"
#include "./ui_mainwindow.h"
#include <cstdlib>
#include <cmath>
#include <cstdio>

MainWindow::MainWindow(QWidget *parent)
    : QMainWindow(parent)
    , ui(new Ui::MainWindow)
{
    ui->setupUi(this);

    py = nullptr;
    direction = 1;
    running = false;

    ui->dial->setMinimum(0);
    ui->dial->setMaximum(2000);
    ui->dial->setValue(0);

    system("pinctrl set 17 op dl");

    ui->label_led->setStyleSheet("background-color: gray; border-radius: 20px;");
    ui->label_direction->setText("CW");
}

MainWindow::~MainWindow()
{
    if (py)
    {
        fprintf(py, "0 1000\n");
        fflush(py);
        pclose(py);
    }

    delete ui;
}

void MainWindow::on_pushButton_clicked()
{
    system("pinctrl set 17 op dh");
    ui->label_led->setStyleSheet("background-color: red; border-radius: 20px;");
}

void MainWindow::on_pushButton_2_clicked()
{
    system("pinctrl set 17 op dl");
    ui->label_led->setStyleSheet("background-color: gray; border-radius: 20px;");
}

void MainWindow::on_pushButton_3_clicked()
{
    ui->label_buzzer->setStyleSheet("background-color: red; border-radius: 20px;");

    if (running) return;

    py = popen("python3 -u /home/rpi/Work/qt/buzzer.py", "w");

    if (!py)
        qFatal("Python start failed");

    running = true;
}

void MainWindow::on_pushButton_4_clicked()
{
    ui->label_buzzer->setStyleSheet("background-color: gray; border-radius: 20px;");

    if (!py) return;

    fprintf(py, "0 1000\n");
    fflush(py);

    pclose(py);
    py = nullptr;

    running = false;

    ui->dial->setValue(1000);
}

void MainWindow::on_pushButton_5_clicked()
{
    direction *= -1;

    if (direction == 1)
        ui->label_direction->setText("CW");
    else
        ui->label_direction->setText("CCW");
}

void MainWindow::on_pushButton_6_clicked() // 새로 만든 종료 버튼
{
    if (py) {
        fprintf(py, "0 0\n");
        fflush(py);
        pclose(py);
        py = nullptr;
    }

    system("pinctrl set 17 op dl");

    this->close();
}

void MainWindow::closeEvent(QCloseEvent *event)
{
    if (py) {
        fprintf(py, "0 0\n");
        fflush(py);
        pclose(py);
    }
    system("pinctrl set 17 op dl");
    event->accept();
}

void MainWindow::on_dial_valueChanged(int value)
{
    if (!py || !running) return;

    static int lastValue = -1;
    if (std::abs(value - lastValue) < 30 && value > 30) return;

    lastValue = value;
    fprintf(py, "%d %d\n", direction, value);
    fflush(py);
}

