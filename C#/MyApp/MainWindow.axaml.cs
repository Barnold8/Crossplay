using System;
using System.Collections;
using Avalonia.Controls;
using Avalonia.Interactivity;

namespace MyApp;

public partial class MainWindow : Window
{
    public MainWindow()
    {
        InitializeComponent();
    }

    private void Add_User(object? sender, RoutedEventArgs e)
    {
        
        StackPanel sp = new StackPanel();

        TextBox tbox = new TextBox();
        tbox.Text = "Enter User Name:";

        sp.Children.Add(tbox);

        Users.Children.Add(sp);

    }

}