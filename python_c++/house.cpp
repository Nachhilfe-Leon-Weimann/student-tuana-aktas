#include <iostream> // für die 'prints' -> cout, endl
#include <string>

using namespace std; // spart uns std:: bspw. bei std::string -> string

class Building
{
protected: // nur in der Klasse Building und allen erbenden (bspw. House)
    int area;
    string adress;

public: // überall
    Building(int area, string adress)
    {
        this->area = area;
        this->adress = adress;
    }

    // <=> __le__
    // Operator < gibt bool zurück (ist kleiner oder nicht?)
    bool operator<(Building *other)
    {
        return this->adress < other->adress;
    }

    Building *operator+(Building *other)
    {
        int newArea = this->area + other->area;
        return new Building(newArea, this->adress);
    }
};

class House : Building
{
private: // nur in der Klasse House
    int num_rooms;
    double price;

public:
    // Konstruktor
    House(int area, string adress, int num_rooms, double price)
        : Building(area, adress) // `super().__init__(...)`
    {
        this->num_rooms = num_rooms;
        this->price = price;
    }

    void display_info()
    {
        cout << "Address: " + adress << endl;
        cout << "Number of Rooms: " << num_rooms << endl;
        cout << "Price: " << price << endl;
    }

    bool is_affordable(double budget)
    {
        return price <= budget;

        // if (price <= budget)
        // {
        //     return true;
        // }
        // else
        // {
        //     return false;
        // }
    }
};